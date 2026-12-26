-- Все настройки игры. Баланс и персонажей меняйте здесь.
local Config = {}

Config.StartCash = 50
Config.MinIncome = 1 -- доход при пустой базе, чтобы игрок не застрял без денег
Config.StartSlots = 4
Config.MaxSlots = 10
Config.SlotBasePrice = 300 -- цена первого дополнительного места
Config.SlotPriceGrowth = 5 -- во сколько раз дорожает каждое следующее
Config.SellShare = 0.5 -- какая доля цены возвращается при продаже

Config.PlotCount = 8 -- столько же поставьте в Max Players
Config.SpawnInterval = 2.5 -- раз в сколько секунд выезжает новый брайнрот
Config.BeltLength = 260
Config.BeltSpeed = 12
Config.BuyDistance = 22

Config.Rarities = {
	Common = { title = "Обычный", color = Color3.fromRGB(190, 200, 210) },
	Rare = { title = "Редкий", color = Color3.fromRGB(70, 160, 255) },
	Epic = { title = "Эпический", color = Color3.fromRGB(180, 90, 255) },
	Legendary = { title = "Легендарный", color = Color3.fromRGB(255, 180, 40) },
	Mythic = { title = "Мифический", color = Color3.fromRGB(255, 70, 90) },
	Secret = { title = "СЕКРЕТНЫЙ", color = Color3.fromRGB(80, 255, 190) },
}

-- weight: чем больше, тем чаще появляется.
-- shape: Block, Ball, Cylinder. hat: Horns, Cup, Propeller, Leaves, Crown, Bulb.
-- id попадает в сохранения игроков: после запуска игры его менять нельзя.
Config.Brainrots = {
	{ id = "tostino", name = "Tostino Saltino", rarity = "Common", price = 25, income = 1, weight = 30, shape = "Block", hat = "Cup", color = Color3.fromRGB(214, 150, 80), accent = Color3.fromRGB(255, 225, 160), scale = 0.9 },
	{ id = "cactuso", name = "Cactuso Ballo", rarity = "Common", price = 60, income = 2, weight = 22, shape = "Cylinder", hat = "Leaves", color = Color3.fromRGB(80, 170, 80), accent = Color3.fromRGB(255, 120, 180), scale = 1 },
	{ id = "gattone", name = "Gattone Vaporone", rarity = "Common", price = 150, income = 5, weight = 16, shape = "Ball", hat = "Horns", color = Color3.fromRGB(150, 150, 165), accent = Color3.fromRGB(90, 90, 110), scale = 1 },
	{ id = "pinguello", name = "Pinguello Frullello", rarity = "Rare", price = 500, income = 14, weight = 12, shape = "Cylinder", hat = "Propeller", color = Color3.fromRGB(45, 60, 100), accent = Color3.fromRGB(255, 160, 50), scale = 1 },
	{ id = "lampadino", name = "Lampadino Nervosino", rarity = "Rare", price = 1200, income = 30, weight = 8, shape = "Ball", hat = "Bulb", color = Color3.fromRGB(90, 200, 230), accent = Color3.fromRGB(255, 240, 120), scale = 1 },
	{ id = "ananasso", name = "Ananasso Furioso", rarity = "Epic", price = 4000, income = 85, weight = 5, shape = "Ball", hat = "Leaves", color = Color3.fromRGB(245, 190, 40), accent = Color3.fromRGB(60, 160, 60), scale = 1.15 },
	{ id = "polpetto", name = "Polpetto Razzetto", rarity = "Epic", price = 9000, income = 170, weight = 3, shape = "Ball", hat = "Propeller", color = Color3.fromRGB(140, 75, 50), accent = Color3.fromRGB(230, 50, 40), scale = 1.15 },
	{ id = "dragonetto", name = "Dragonetto Spaghetto", rarity = "Legendary", price = 35000, income = 550, weight = 2, shape = "Block", hat = "Horns", color = Color3.fromRGB(220, 60, 50), accent = Color3.fromRGB(255, 215, 110), scale = 1.3 },
	{ id = "robotozzo", name = "Robotozzo Gelatozzo", rarity = "Legendary", price = 80000, income = 1100, weight = 1.2, shape = "Block", hat = "Bulb", color = Color3.fromRGB(250, 170, 200), accent = Color3.fromRGB(110, 230, 220), scale = 1.3 },
	{ id = "frigolone", name = "Frigolone Tuonone", rarity = "Mythic", price = 400000, income = 4500, weight = 0.5, shape = "Block", hat = "Propeller", color = Color3.fromRGB(235, 245, 255), accent = Color3.fromRGB(60, 110, 255), scale = 1.5 },
	{ id = "cometa", name = "Cometa Zuccherella", rarity = "Mythic", price = 1000000, income = 10000, weight = 0.25, shape = "Ball", hat = "Horns", color = Color3.fromRGB(120, 60, 200), accent = Color3.fromRGB(255, 130, 230), scale = 1.5 },
	{ id = "brodino", name = "Re Brodino Supremo", rarity = "Secret", price = 10000000, income = 75000, weight = 0.05, shape = "Cylinder", hat = "Crown", color = Color3.fromRGB(30, 30, 40), accent = Color3.fromRGB(255, 205, 50), scale = 1.8 },
}

Config.ById = {}
for _, info in Config.Brainrots do
	Config.ById[info.id] = info
end

export type Brainrot = typeof(Config.Brainrots[1])

-- Где на дорожке находится брайнрот через age секунд после появления.
function Config.beltCFrame(age: number): CFrame
	local position = Vector3.new(-Config.BeltLength / 2 + age * Config.BeltSpeed, 1, 0)
	return CFrame.lookAt(position, position + Vector3.xAxis)
end

function Config.beltLifetime(): number
	return Config.BeltLength / Config.BeltSpeed
end

function Config.formatNumber(n: number): string
	local suffixes = { "", "K", "M", "B", "T", "Qa", "Qi" }
	local index = 1
	while n >= 1000 and index < #suffixes do
		n /= 1000
		index += 1
	end
	if index == 1 then
		return tostring(math.floor(n))
	end
	-- Округляем вниз, чтобы не показывать денег больше, чем есть.
	local text = string.format("%.2f", math.floor(n * 100) / 100)
	text = string.gsub(text, "%.?0+$", "")
	return text .. suffixes[index]
end

return Config
