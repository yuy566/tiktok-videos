-- Правила игры без привязки к Roblox: деньги, места, покупка, продажа.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)

local Economy = {}

-- owned: по строке на каждое открытое место, "" означает пустое.
export type Data = { cash: number, slots: number, owned: { string } }

function Economy.newData(): Data
	return { cash = Config.StartCash, slots = Config.StartSlots, owned = table.create(Config.StartSlots, "") }
end

-- Приводит сохранение к правильному виду, даже если оно старое или испорчено.
function Economy.sanitize(raw: any): Data
	local data = Economy.newData()
	if type(raw) ~= "table" then
		return data
	end
	if type(raw.cash) == "number" and raw.cash >= 0 and raw.cash < math.huge then
		data.cash = raw.cash
	end
	if type(raw.slots) == "number" and raw.slots == raw.slots then
		data.slots = math.clamp(math.floor(raw.slots), Config.StartSlots, Config.MaxSlots)
	end
	for i = 1, data.slots do
		local id = type(raw.owned) == "table" and raw.owned[i]
		data.owned[i] = if type(id) == "string" and Config.ById[id] then id else ""
	end
	return data
end

function Economy.income(data: Data): number
	local total = 0
	for _, id in data.owned do
		local info = Config.ById[id]
		if info then
			total += info.income
		end
	end
	return math.max(total, Config.MinIncome)
end

-- roll: случайное число от 0 до 1.
function Economy.pick(roll: number): Config.Brainrot
	local total = 0
	for _, info in Config.Brainrots do
		total += info.weight
	end
	local left = roll * total
	for _, info in Config.Brainrots do
		left -= info.weight
		if left < 0 then
			return info
		end
	end
	return Config.Brainrots[1]
end

function Economy.buy(data: Data, id: string): (number?, string?)
	local info = Config.ById[id]
	if not info then
		return nil, "Такого брайнрота нет"
	end
	local slot = table.find(data.owned, "")
	if not slot then
		return nil, "Нет места на базе! Продай кого-нибудь или купи место"
	end
	if data.cash < info.price then
		return nil, "Не хватает $" .. Config.formatNumber(math.ceil(info.price - data.cash))
	end
	data.cash -= info.price
	data.owned[slot] = id
	return slot, nil
end

function Economy.sellPrice(id: string): number
	local info = Config.ById[id]
	return if info then math.floor(info.price * Config.SellShare) else 0
end

function Economy.sell(data: Data, slot: number): number?
	local id = data.owned[slot]
	if not id or id == "" then
		return nil
	end
	local price = Economy.sellPrice(id)
	data.owned[slot] = ""
	data.cash += price
	return price
end

-- nil, если все места уже открыты.
function Economy.nextSlotPrice(data: Data): number?
	if data.slots >= Config.MaxSlots then
		return nil
	end
	return Config.SlotBasePrice * Config.SlotPriceGrowth ^ (data.slots - Config.StartSlots)
end

function Economy.buySlot(data: Data): (boolean, string?)
	local price = Economy.nextSlotPrice(data)
	if not price then
		return false, "Все места уже открыты"
	end
	if data.cash < price then
		return false, "Не хватает $" .. Config.formatNumber(math.ceil(price - data.cash))
	end
	data.cash -= price
	data.slots += 1
	data.owned[data.slots] = ""
	return true, nil
end

return Economy
