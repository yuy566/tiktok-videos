local Players = game:GetService("Players")
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local RunService = game:GetService("RunService")
local TweenService = game:GetService("TweenService")

local Config = require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Config"))
local buyRemote = ReplicatedStorage:WaitForChild("Buy") :: RemoteEvent
local notifyRemote = ReplicatedStorage:WaitForChild("Notify") :: RemoteEvent
local belt = workspace:WaitForChild("BeltItems")
local player = Players.LocalPlayer

---------------------------------------------------------------- интерфейс

local gui = Instance.new("ScreenGui")
gui.Name = "Hud"
gui.ResetOnSpawn = false
gui.Parent = player:WaitForChild("PlayerGui")

local function text(size: UDim2, position: UDim2, anchor: Vector2, color: Color3): TextLabel
	local l = Instance.new("TextLabel")
	l.Size = size
	l.Position = position
	l.AnchorPoint = anchor
	l.BackgroundTransparency = 1
	l.Font = Enum.Font.FredokaOne
	l.TextScaled = true
	l.TextColor3 = color
	l.TextStrokeTransparency = 0.3
	l.Text = ""
	l.Parent = gui
	return l
end

local cashLabel = text(UDim2.fromScale(0.25, 0.07), UDim2.fromScale(0.015, 0.45), Vector2.new(0, 0.5), Color3.fromRGB(120, 255, 130))
cashLabel.TextXAlignment = Enum.TextXAlignment.Left
local incomeLabel = text(UDim2.fromScale(0.25, 0.04), UDim2.fromScale(0.015, 0.51), Vector2.new(0, 0.5), Color3.new(1, 1, 1))
incomeLabel.TextXAlignment = Enum.TextXAlignment.Left
local toast = text(UDim2.fromScale(0.6, 0.06), UDim2.fromScale(0.5, 0.16), Vector2.new(0.5, 0.5), Color3.new(1, 1, 1))

local function refresh()
	cashLabel.Text = "$" .. Config.formatNumber((player:GetAttribute("Cash") :: number?) or 0)
	incomeLabel.Text = "+$" .. Config.formatNumber((player:GetAttribute("Income") :: number?) or 0) .. "/сек"
end
player:GetAttributeChangedSignal("Cash"):Connect(refresh)
player:GetAttributeChangedSignal("Income"):Connect(refresh)
refresh()

local toastCount = 0
local function showToast(message: string, good: boolean)
	toastCount += 1
	local current = toastCount
	toast.Text = message
	toast.TextColor3 = if good then Color3.fromRGB(120, 255, 130) else Color3.fromRGB(255, 110, 110)
	toast.TextTransparency = 0
	toast.TextStrokeTransparency = 0.3
	task.delay(2.5, function()
		if current == toastCount then
			TweenService:Create(toast, TweenInfo.new(0.4), { TextTransparency = 1, TextStrokeTransparency = 1 }):Play()
		end
	end)
end
notifyRemote.OnClientEvent:Connect(showToast)
showToast("Купи брайнрота на дорожке: он будет приносить деньги!", true)

---------------------------------------------------------------- дорожка

local moving: { [Model]: number } = {}

local function onItem(item: Instance)
	local root = item:WaitForChild("Root", 5)
	local spawnedAt = item:GetAttribute("SpawnedAt") :: number?
	if not item:IsA("Model") or not root or not spawnedAt or item.Parent ~= belt then
		return
	end
	local p = Instance.new("ProximityPrompt")
	p.ActionText = "Купить за $" .. Config.formatNumber(item:GetAttribute("Price") :: number)
	p.ObjectText = item.Name
	p.HoldDuration = 0.4
	p.MaxActivationDistance = 14
	p.RequiresLineOfSight = false
	p.Parent = root
	p.Triggered:Connect(function()
		buyRemote:FireServer(item:GetAttribute("Uid"))
	end)
	moving[item] = spawnedAt
end

belt.ChildAdded:Connect(onItem)
belt.ChildRemoved:Connect(function(item)
	moving[item :: Model] = nil
end)
for _, item in belt:GetChildren() do
	task.spawn(onItem, item)
end

RunService.RenderStepped:Connect(function()
	local now = workspace:GetServerTimeNow()
	for model, spawnedAt in moving do
		local age = math.clamp(now - spawnedAt, 0, Config.beltLifetime())
		-- Лёгкое подпрыгивание, чтобы казалось, что они идут.
		local hop = math.abs(math.sin(age * 7)) * 0.5
		model:PivotTo(Config.beltCFrame(age) * CFrame.new(0, hop, 0) * CFrame.Angles(0, 0, math.sin(age * 7) * 0.08))
	end
end)
