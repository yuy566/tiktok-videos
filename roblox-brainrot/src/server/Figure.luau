-- Собирает фигурку брайнрота из деталей по описанию из Config.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)

local Figure = {}

local WHITE = Color3.new(1, 1, 1)
local BLACK = Color3.fromRGB(20, 20, 25)

local function label(parent: Instance, order: number, text: string, color: Color3)
	local l = Instance.new("TextLabel")
	l.Size = UDim2.fromScale(1, 0.33)
	l.Position = UDim2.fromScale(0, (order - 1) / 3)
	l.BackgroundTransparency = 1
	l.Font = Enum.Font.FredokaOne
	l.TextScaled = true
	l.TextColor3 = color
	l.TextStrokeTransparency = 0.2
	l.Text = text
	l.Parent = parent
end

-- showPrice: на дорожке показываем цену, на базе только доход.
function Figure.build(info: Config.Brainrot, showPrice: boolean): Model
	local s = info.scale
	local model = Instance.new("Model")
	model.Name = info.name

	-- Невидимая точка у ног: за неё фигурку двигают и ставят.
	local root = Instance.new("Part")
	root.Name = "Root"
	root.Size = Vector3.new(1, 0.2, 1)
	root.Transparency = 1
	root.Anchored = true
	root.CanCollide = false
	root.CFrame = CFrame.new()
	root.Parent = model
	model.PrimaryPart = root

	local function add(shape: Enum.PartType, size: Vector3, cframe: CFrame, color: Color3, material: Enum.Material?)
		local p = Instance.new("Part")
		p.Anchored = true
		p.CanCollide = false
		p.TopSurface = Enum.SurfaceType.Smooth
		p.BottomSurface = Enum.SurfaceType.Smooth
		p.Shape = shape
		p.Size = size * s
		p.CFrame = CFrame.new(cframe.Position * s) * cframe.Rotation
		p.Color = color
		p.Material = material or Enum.Material.SmoothPlastic
		p.Parent = model
	end
	-- У цилиндра ось идёт вдоль X, поэтому ставим его вертикально.
	local upright = CFrame.Angles(0, 0, math.pi / 2)

	for _, side in { -1, 1 } do
		add(Enum.PartType.Block, Vector3.new(0.6, 1.2, 0.6), CFrame.new(side * 0.7, 0.6, 0), info.accent)
		add(Enum.PartType.Block, Vector3.new(0.8, 0.4, 1.2), CFrame.new(side * 0.7, 0.2, -0.3), BLACK)
		add(Enum.PartType.Block, Vector3.new(0.5, 1.5, 0.5), CFrame.new(side * 1.75, 2.4, 0) * CFrame.Angles(0, 0, side * 0.5), info.accent)
	end

	if info.shape == "Ball" then
		add(Enum.PartType.Ball, Vector3.new(3.2, 3.2, 3.2), CFrame.new(0, 2.7, 0), info.color)
	elseif info.shape == "Cylinder" then
		add(Enum.PartType.Cylinder, Vector3.new(3.2, 2.8, 2.8), CFrame.new(0, 2.7, 0) * upright, info.color)
	else
		add(Enum.PartType.Block, Vector3.new(2.9, 3.2, 2.4), CFrame.new(0, 2.7, 0), info.color)
	end
	local front = if info.shape == "Ball" then -1.35 elseif info.shape == "Cylinder" then -1.25 else -1.15

	for _, side in { -1, 1 } do
		add(Enum.PartType.Ball, Vector3.new(0.9, 0.9, 0.9), CFrame.new(side * 0.55, 3.2, front), WHITE)
		add(Enum.PartType.Ball, Vector3.new(0.45, 0.45, 0.45), CFrame.new(side * 0.5, 3.15, front - 0.32), BLACK)
	end
	add(Enum.PartType.Block, Vector3.new(1, 0.25, 0.3), CFrame.new(0, 2.3, front - 0.15), BLACK)

	local top = 4.3
	if info.hat == "Horns" then
		for _, side in { -1, 1 } do
			add(Enum.PartType.Block, Vector3.new(0.5, 1.3, 0.5), CFrame.new(side * 0.9, top, 0) * CFrame.Angles(0, 0, -side * 0.4), info.accent)
		end
	elseif info.hat == "Cup" then
		add(Enum.PartType.Cylinder, Vector3.new(1, 1.4, 1.4), CFrame.new(0, top + 0.4, 0) * upright, info.accent)
	elseif info.hat == "Propeller" then
		add(Enum.PartType.Cylinder, Vector3.new(0.9, 0.3, 0.3), CFrame.new(0, top + 0.3, 0) * upright, BLACK)
		add(Enum.PartType.Block, Vector3.new(3.4, 0.15, 0.5), CFrame.new(0, top + 0.8, 0), info.accent)
	elseif info.hat == "Leaves" then
		for i = 0, 4 do
			add(Enum.PartType.Block, Vector3.new(0.4, 1.4, 0.15), CFrame.new(0, top, 0) * CFrame.Angles(0, i * math.pi * 2 / 5, 0) * CFrame.Angles(0.5, 0, 0) * CFrame.new(0, 0.6, 0), info.accent)
		end
	elseif info.hat == "Bulb" then
		add(Enum.PartType.Ball, Vector3.new(1.4, 1.4, 1.4), CFrame.new(0, top + 0.6, 0), info.accent, Enum.Material.Neon)
	elseif info.hat == "Crown" then
		add(Enum.PartType.Cylinder, Vector3.new(0.6, 2.2, 2.2), CFrame.new(0, top + 0.3, 0) * upright, info.accent, Enum.Material.Neon)
		for i = 0, 4 do
			add(Enum.PartType.Block, Vector3.new(0.4, 0.9, 0.2), CFrame.new(0, top + 0.9, 0) * CFrame.Angles(0, i * math.pi * 2 / 5, 0) * CFrame.new(0, 0, -0.95), info.accent, Enum.Material.Neon)
		end
	end

	local rarity = Config.Rarities[info.rarity]
	local gui = Instance.new("BillboardGui")
	gui.Name = "Info"
	gui.Size = UDim2.fromScale(9, 3.6)
	gui.StudsOffsetWorldSpace = Vector3.new(0, 7.2 * s, 0)
	gui.MaxDistance = 90
	gui.Parent = root
	label(gui, 1, info.name, WHITE)
	label(gui, 2, rarity.title, rarity.color)
	local income = "+$" .. Config.formatNumber(info.income) .. "/сек"
	label(gui, 3, if showPrice then "$" .. Config.formatNumber(info.price) .. "  •  " .. income else income, Color3.fromRGB(120, 255, 130))

	return model
end

return Figure
