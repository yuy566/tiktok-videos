-- Прогон сервера игры вне Roblox: lune run tests/run.luau
-- Движок здесь заменён заглушками; вид, физику и клиент проверяйте в Studio.
local fs = require("@lune/fs")
local luau = require("@lune/luau")
local process = require("@lune/process")
local roblox = require("@lune/roblox")
local serde = require("@lune/serde")
local task = require("@lune/task")

local clock = 1000
local function signal()
	local list = {}
	return {
		Connect = function(_, fn)
			table.insert(list, fn)
		end,
		Fire = function(_, ...)
			for _, fn in list do
				task.spawn(fn, ...)
			end
		end,
	}
end
local function perInstance(class, name)
	local all = {}
	roblox.implementProperty(class, name, function(inst)
		for _, pair in all do
			if pair[1] == inst then
				return pair[2]
			end
		end
		local s = signal()
		table.insert(all, { inst, s })
		return s
	end)
end
perInstance("ProximityPrompt", "Triggered")
perInstance("RemoteEvent", "OnServerEvent")
perInstance("Player", "CharacterAdded")
local messages = {}
roblox.implementMethod("RemoteEvent", "FireClient", function(_, _, text, good)
	table.insert(messages, { text = text, good = good })
end)
roblox.implementMethod("Workspace", "GetServerTimeNow", function()
	return clock
end)
roblox.implementMethod("Model", "PivotTo", function(model, target)
	local from = model.PrimaryPart.CFrame:Inverse()
	for _, d in model:GetDescendants() do
		if d:IsA("BasePart") then
			d.CFrame = target * (from * d.CFrame)
		end
	end
end)

local saved = {}
local broken = false
local store = {
	GetAsync = function(_, key)
		assert(not broken, "DataStore недоступен")
		return saved[key]
	end,
	SetAsync = function(_, key, value)
		saved[key] = value
	end,
}
local dm = roblox.Instance.new("DataModel")
local ws = dm:GetService("Workspace")
local rs = roblox.Instance.new("Folder")
local playersFolder = roblox.Instance.new("Folder")
local Players = { PlayerAdded = signal(), PlayerRemoving = signal(), GetPlayers = function()
	return {}
end }
local services = {
	Players = Players,
	ReplicatedStorage = rs,
	DataStoreService = { GetDataStore = function()
		return store
	end },
}
local closing
local fakeGame = {
	GetService = function(_, name)
		return if name == "ReplicatedStorage" then { Shared = { Config = "src/shared/Config.luau" }, instance = rs } else services[name]
	end,
	BindToClose = function(_, fn)
		closing = fn
	end,
}

local loops = {}
local fakeTask = {
	spawn = task.spawn,
	delay = function() end,
	wait = function(t)
		if t and t >= 1 then
			loops[coroutine.running()] = t
			return coroutine.yield()
		end
		return t or 0
	end,
}
local cache = {}
local env
local function load(path)
	if cache[path] == nil then
		local source = fs.readFile(path)
		-- Настоящего ReplicatedStorage нет: подменяем папку для новых объектов.
		source = source:gsub("%.Parent = ReplicatedStorage", ".Parent = ReplicatedStorage.instance")
		source = source:gsub("player%.Parent ~= Players", "player.Parent == nil")
		-- Встроенное свойство Character в Lune подменить нельзя.
		source = source:gsub("player%.Character\n", "player.FakeCharacter\n")
		cache[path] = luau.load(luau.compile(source), { debugName = path, environment = env })() or true
	end
	return cache[path]
end
env = {
	game = fakeGame,
	workspace = ws,
	script = { Parent = { Economy = "src/server/Economy.luau", Figure = "src/server/Figure.luau", World = "src/server/World.luau" } },
	require = load,
	task = fakeTask,
	Random = { new = function()
		return { NextNumber = function()
			return 0
		end }
	end },
	warn = function() end,
}
for _, name in { "Instance", "Vector3", "Vector2", "CFrame", "Color3", "UDim2", "Enum" } do
	env[name] = roblox[name]
end

-- В Lune 0.8 lookAt вдоль Z смотрит от цели, а не на неё; считаем как в Roblox.
env.CFrame = setmetatable({
	lookAt = function(at, target)
		local look = (target - at).Unit
		local right = look:Cross(roblox.Vector3.yAxis).Unit
		local up = right:Cross(look)
		return roblox.CFrame.new(at.X, at.Y, at.Z, right.X, up.X, -look.X, right.Y, up.Y, -look.Y, right.Z, up.Z, -look.Z)
	end,
}, { __index = roblox.CFrame })

local Config = load("src/shared/Config.luau")
local Economy = load("src/server/Economy.luau")

---------------------------------------------------------------- правила
assert(Config.formatNumber(999) == "999")
assert(Config.formatNumber(1000) == "1K")
assert(Config.formatNumber(100500) == "100.5K")
assert(Config.formatNumber(10e6) == "10M")
assert(Economy.pick(0).id == Config.Brainrots[1].id)
assert(Economy.pick(0.9999999).id == Config.Brainrots[#Config.Brainrots].id)
for _, info in Config.Brainrots do
	assert(Config.Rarities[info.rarity], info.id)
end
local dirty = Economy.sanitize({ cash = 0 / 0, slots = 999, owned = { "tostino", "нет такого", 5 } })
assert(dirty.cash == Config.StartCash and dirty.slots == Config.MaxSlots)
assert(dirty.owned[1] == "tostino" and dirty.owned[2] == "" and #dirty.owned == Config.MaxSlots)
assert(Economy.income(Economy.newData()) >= 1, "игрок не должен застрять без дохода")
local full = Economy.newData()
full.cash = 1e12
for _ = 1, Config.StartSlots do
	assert(Economy.buy(full, "tostino"))
end
assert(not Economy.buy(full, "tostino"), "на полную базу купить нельзя")
while Economy.nextSlotPrice(full) do
	assert(Economy.buySlot(full))
end
assert(full.slots == Config.MaxSlots and not Economy.buySlot(full))

---------------------------------------------------------------- сервер целиком
load("src/server/Main.server.luau")
for _, d in ws:GetDescendants() do
	if d.Name == "Back" then
		assert(math.abs(d.CFrame.Position.Z) > 60, "база открыта к дорожке")
	end
end
local function join(id)
	local p = roblox.Instance.new("Player")
	p.UserId = id
	p.DisplayName = "P" .. id
	p.Parent = playersFolder
	Players.PlayerAdded:Fire(p)
	return p
end
local position = roblox.Vector3.new(0, 0, 0)
roblox.implementProperty("Player", "FakeCharacter", function()
	return { WaitForChild = function()
		return true
	end, PivotTo = function() end, GetPivot = function()
		return { Position = position }
	end }
end)
local function find(root, class, text)
	for _, d in root:GetDescendants() do
		if d.ClassName == class and (d.ActionText:find(text, 1, true)) then
			return d
		end
	end
	return nil
end

local a = join(1)
assert(a:GetAttribute("Cash") == Config.StartCash)
local buy = rs:FindFirstChild("Buy").OnServerEvent
local belt = ws:FindFirstChild("BeltItems")
local uid = belt:GetChildren()[1]:GetAttribute("Uid")
clock += 2

buy:Fire(a, uid)
assert(a:GetAttribute("Cash") == Config.StartCash, "издалека купить нельзя")
buy:Fire(a, { "мусор" })
position = Config.beltCFrame(2).Position
buy:Fire(a, uid)
assert(a:GetAttribute("Cash") == 25 and #belt:GetChildren() == 0, "покупка")
buy:Fire(a, uid)
assert(a:GetAttribute("Cash") == 25, "дважды одного не купить")

local b = join(2)
local sell = find(ws, "ProximityPrompt", "Продать")
sell.Triggered:Fire(b)
assert(a:GetAttribute("Cash") == 25, "чужого продать нельзя")

for thread, t in table.clone(loops) do
	if t == 1 then
		loops[thread] = nil
		coroutine.resume(thread, 10)
	end
end
assert(a:GetAttribute("Cash") == 35, "доход за 10 секунд")

Players.PlayerRemoving:Fire(a)
assert(saved["1"].cash == 35 and saved["1"].owned[1] == "tostino", "сохранение при выходе")
assert(not find(ws, "ProximityPrompt", "Продать"), "база очищена")
a = join(1)
assert(a:GetAttribute("Cash") == 35, "загрузка")
find(ws, "ProximityPrompt", "Продать").Triggered:Fire(a)
assert(a:GetAttribute("Cash") == 47, "продажа")

for id = 3, Config.PlotCount + 1 do
	join(id)
end
assert(messages[#messages].text:find("Все базы заняты", 1, true), "лишний игрок ждёт")
Players.PlayerRemoving:Fire(b)
local found = false
for _, d in ws:GetDescendants() do
	if d.ClassName == "TextLabel" and d.Text == "База P" .. (Config.PlotCount + 1) then
		found = true
	end
end
assert(found, "ждавший получил освободившуюся базу")

closing()
assert(saved["1"].cash == 47, "сохранение при закрытии сервера")

-- Сбой загрузки не должен затирать прогресс.
saved["99"] = { cash = 777, slots = 4, owned = {} }
broken = true
local before = table.clone(loops)
local victim = join(99)
for _ = 1, 2 do
	for thread in table.clone(loops) do
		if not before[thread] then
			loops[thread] = nil
			coroutine.resume(thread)
		end
	end
end
assert(victim:GetAttribute("Cash") == Config.StartCash)
Players.PlayerRemoving:Fire(victim)
assert(saved["99"].cash == 777, "сохранение не затёрто")

---------------------------------------------------------------- выгрузка для картинки
if process.args[1] then
	local Figure = load("src/server/Figure.luau")
	for i, info in Config.Brainrots do
		local m = Figure.build(info, true)
		m:PivotTo(Config.beltCFrame(i * 1.6))
		m.Parent = ws
	end
	local out = {}
	for _, d in ws:GetDescendants() do
		if d:IsA("BasePart") and d.Transparency < 1 then
			local shape = if d.ClassName == "Part" then d.Shape.Name else "Block"
			table.insert(out, { s = shape, z = { d.Size.X, d.Size.Y, d.Size.Z }, c = { d.CFrame:GetComponents() }, k = { d.Color.R, d.Color.G, d.Color.B } })
		end
	end
	fs.writeFile(process.args[1], serde.encode("json", out))
end
print("Все проверки прошли")
process.exit(0)
