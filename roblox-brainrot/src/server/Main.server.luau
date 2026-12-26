local DataStoreService = game:GetService("DataStoreService")
local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")

local Config = require(ReplicatedStorage.Shared.Config)
local Economy = require(script.Parent.Economy)
local Figure = require(script.Parent.Figure)
local World = require(script.Parent.World)

type Session = {
	data: Economy.Data,
	plot: World.Plot?,
	canSave: boolean, -- false, если сохранение не загрузилось: иначе затрём прогресс
	things: { Instance }, -- всё, что надо убрать с базы при выходе
	figures: { [number]: Model },
}

local function remote(name: string): RemoteEvent
	local r = Instance.new("RemoteEvent")
	r.Name = name
	r.Parent = ReplicatedStorage
	return r
end
local buyRemote = remote("Buy")
local notifyRemote = remote("Notify")

local belt = Instance.new("Folder")
belt.Name = "BeltItems"
belt.Parent = workspace

local plots = World.build(workspace)
local plotOwner: { [World.Plot]: Player } = {}
local sessions: { [Player]: Session } = {}
local beltItems: { [string]: { id: string, spawnedAt: number, model: Model } } = {}

---------------------------------------------------------------- сохранения

local store: DataStore? = nil
do
	local ok, result = pcall(function()
		return DataStoreService:GetDataStore("BrainrotBase_v1")
	end)
	if ok then
		store = result
	else
		warn("Сохранения выключены:", result)
	end
end

local function load(player: Player): (Economy.Data, boolean)
	if store then
		for attempt = 1, 3 do
			local ok, result = pcall(store.GetAsync, store, tostring(player.UserId))
			if ok then
				return Economy.sanitize(result), true
			end
			warn("Не удалось загрузить сохранение:", result)
			if attempt < 3 then
				task.wait(attempt)
			end
		end
	end
	return Economy.newData(), false
end

local function save(player: Player, session: Session)
	if not store or not session.canSave then
		return
	end
	local snapshot = { cash = session.data.cash, slots = session.data.slots, owned = table.clone(session.data.owned) }
	for attempt = 1, 3 do
		local ok, err = pcall(store.SetAsync, store, tostring(player.UserId), snapshot)
		if ok then
			return
		end
		warn("Не удалось сохранить:", err)
		if attempt < 3 then
			task.wait(attempt)
		end
	end
end

---------------------------------------------------------------- база игрока

local function publish(player: Player, session: Session)
	player:SetAttribute("Cash", session.data.cash)
	player:SetAttribute("Income", Economy.income(session.data))
	local stats = player:FindFirstChild("leaderstats")
	local cash = stats and stats:FindFirstChild("Деньги")
	if cash and cash:IsA("NumberValue") then
		cash.Value = math.floor(session.data.cash)
	end
end

local function prompt(session: Session, parent: Instance, action: string, object: string): ProximityPrompt
	local p = Instance.new("ProximityPrompt")
	p.ActionText = action
	p.ObjectText = object
	p.HoldDuration = 0.8
	p.MaxActivationDistance = 9
	p.RequiresLineOfSight = false
	p.Parent = parent
	table.insert(session.things, p)
	return p
end

local function showSlot(player: Player, session: Session, slot: number)
	local plot = session.plot
	if not plot then
		return
	end
	local old = session.figures[slot]
	if old then
		old:Destroy()
		session.figures[slot] = nil
	end
	local open = slot <= session.data.slots
	local pedestal = plot.slots[slot]
	pedestal.Transparency = if open then 0 else 0.8
	pedestal.Color = Color3.fromRGB(70, 70, 80)

	local info = Config.ById[session.data.owned[slot]]
	if not info then
		return
	end
	pedestal.Color = Config.Rarities[info.rarity].color
	local model = Figure.build(info, false)
	model:PivotTo(pedestal.CFrame * CFrame.new(0, 0.5, 0))
	local sell = prompt(session, model.PrimaryPart :: Part, "Продать за $" .. Config.formatNumber(Economy.sellPrice(info.id)), info.name)
	sell.Triggered:Connect(function(who)
		if who ~= player or sessions[player] ~= session or session.figures[slot] ~= model then
			return
		end
		local price = Economy.sell(session.data, slot)
		if price then
			showSlot(player, session, slot)
			publish(player, session)
			notifyRemote:FireClient(player, "Продано за $" .. Config.formatNumber(price), true)
		end
	end)
	model.Parent = plot.model
	session.figures[slot] = model
end

local function toHome(player: Player)
	local session = sessions[player]
	local character = player.Character
	if session and session.plot and character and character:WaitForChild("HumanoidRootPart", 5) then
		task.wait() -- Roblox сам ставит персонажа на точку появления, ждём этого
		character:PivotTo(session.plot.home)
	end
end

local function givePlot(player: Player, session: Session)
	for _, plot in plots do
		if not plotOwner[plot] then
			plotOwner[plot] = player
			session.plot = plot
			break
		end
	end
	local plot = session.plot
	if not plot then
		notifyRemote:FireClient(player, "Все базы заняты. Подожди, пока освободится", false)
		return
	end
	plot.sign.Text = "База " .. player.DisplayName
	for slot = 1, Config.MaxSlots do
		showSlot(player, session, slot)
	end

	local upgrade = prompt(session, plot.upgrade, "Купить", "")
	local function refresh()
		local price = Economy.nextSlotPrice(session.data)
		upgrade.Enabled = price ~= nil
		upgrade.ObjectText = if price then "Новое место: $" .. Config.formatNumber(price) else ""
	end
	refresh()
	upgrade.Triggered:Connect(function(who)
		if who ~= player or sessions[player] ~= session then
			return
		end
		local ok, err = Economy.buySlot(session.data)
		if ok then
			showSlot(player, session, session.data.slots)
			publish(player, session)
			refresh()
			notifyRemote:FireClient(player, "Открыто новое место!", true)
		else
			notifyRemote:FireClient(player, err, false)
		end
	end)
	toHome(player)
end

local function onJoin(player: Player)
	local data, canSave = load(player)
	if player.Parent ~= Players then
		return -- вышел, пока грузилось
	end
	local session: Session = { data = data, plot = nil, canSave = canSave, things = {}, figures = {} }
	sessions[player] = session

	local stats = Instance.new("Folder")
	stats.Name = "leaderstats"
	local cash = Instance.new("NumberValue")
	cash.Name = "Деньги"
	cash.Parent = stats
	stats.Parent = player
	publish(player, session)

	player.CharacterAdded:Connect(function()
		toHome(player)
	end)
	if not canSave then
		notifyRemote:FireClient(player, "Сохранение не загрузилось: прогресс этой игры не запишется", false)
	end
	givePlot(player, session)
end

local function onLeave(player: Player)
	local session = sessions[player]
	if not session then
		return
	end
	sessions[player] = nil
	local plot = session.plot
	if plot then
		for _, thing in session.things do
			thing:Destroy()
		end
		for _, model in session.figures do
			model:Destroy()
		end
		for _, pedestal in plot.slots do
			pedestal.Color = Color3.fromRGB(70, 70, 80)
			pedestal.Transparency = 0
		end
		plot.sign.Text = "Свободная база"
		plotOwner[plot] = nil
		-- Отдаём базу тому, кто ждал.
		for other, waiting in sessions do
			if not waiting.plot then
				task.spawn(givePlot, other, waiting)
				break
			end
		end
	end
	save(player, session)
end

---------------------------------------------------------------- дорожка

buyRemote.OnServerEvent:Connect(function(player: Player, uid: unknown)
	local session = sessions[player]
	if not session or not session.plot or type(uid) ~= "string" then
		return
	end
	local item = beltItems[uid]
	if not item then
		notifyRemote:FireClient(player, "Уже купили или уехал!", false)
		return
	end
	-- Клиенту не верим: сами проверяем, что игрок стоит рядом.
	local character = player.Character
	local at = Config.beltCFrame(workspace:GetServerTimeNow() - item.spawnedAt).Position
	if not character or (character:GetPivot().Position - at).Magnitude > Config.BuyDistance then
		notifyRemote:FireClient(player, "Подойди ближе", false)
		return
	end
	local slot, err = Economy.buy(session.data, item.id)
	if not slot then
		notifyRemote:FireClient(player, err, false)
		return
	end
	beltItems[uid] = nil
	item.model:Destroy()
	showSlot(player, session, slot)
	publish(player, session)
	notifyRemote:FireClient(player, Config.ById[item.id].name .. " теперь твой!", true)
end)

local random = Random.new()
local nextUid = 0
local function spawnItem()
	nextUid += 1
	local uid = tostring(nextUid)
	local info = Economy.pick(random:NextNumber())
	local model = Figure.build(info, true)
	local now = workspace:GetServerTimeNow()
	model:SetAttribute("Uid", uid)
	model:SetAttribute("SpawnedAt", now)
	model:SetAttribute("Price", info.price)
	model:PivotTo(Config.beltCFrame(0))
	beltItems[uid] = { id = info.id, spawnedAt = now, model = model }
	model.Parent = belt -- по дорожке его плавно двигает клиент
	task.delay(Config.beltLifetime(), function()
		if beltItems[uid] then
			beltItems[uid] = nil
			model:Destroy()
		end
	end)
end

---------------------------------------------------------------- запуск

Players.PlayerAdded:Connect(onJoin)
Players.PlayerRemoving:Connect(onLeave)
for _, player in Players:GetPlayers() do
	task.spawn(onJoin, player)
end

task.spawn(function()
	while true do
		spawnItem()
		task.wait(Config.SpawnInterval)
	end
end)

task.spawn(function()
	while true do
		local dt = task.wait(1)
		for player, session in sessions do
			session.data.cash += Economy.income(session.data) * dt
			publish(player, session)
		end
	end
end)

task.spawn(function()
	while true do
		task.wait(120)
		for player, session in table.clone(sessions) do
			if sessions[player] == session then
				task.spawn(save, player, session)
			end
		end
	end
end)

game:BindToClose(function()
	local left = 0
	for player, session in table.clone(sessions) do
		left += 1
		task.spawn(function()
			save(player, session)
			left -= 1
		end)
	end
	while left > 0 do
		task.wait()
	end
end)
