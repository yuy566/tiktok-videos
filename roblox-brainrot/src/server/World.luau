-- Строит карту: землю, дорожку и базы.
local ReplicatedStorage = game:GetService("ReplicatedStorage")
local Config = require(ReplicatedStorage.Shared.Config)

local World = {}

export type Plot = { model: Model, home: CFrame, slots: { Part }, sign: TextLabel, upgrade: Part }

local function part(parent: Instance, name: string, size: Vector3, cframe: CFrame, color: Color3, material: Enum.Material?): Part
	local p = Instance.new("Part")
	p.Name = name
	p.Anchored = true
	p.TopSurface = Enum.SurfaceType.Smooth
	p.BottomSurface = Enum.SurfaceType.Smooth
	p.Size = size
	p.CFrame = cframe
	p.Color = color
	p.Material = material or Enum.Material.SmoothPlastic
	p.Parent = parent
	return p
end

local PLOT_COLORS = {
	Color3.fromRGB(255, 105, 120),
	Color3.fromRGB(255, 170, 70),
	Color3.fromRGB(250, 220, 80),
	Color3.fromRGB(110, 210, 110),
	Color3.fromRGB(80, 210, 210),
	Color3.fromRGB(90, 150, 255),
	Color3.fromRGB(170, 120, 255),
	Color3.fromRGB(255, 130, 210),
}

local function buildPlot(parent: Instance, index: number): Plot
	local perSide = Config.PlotCount / 2
	local column = (index - 1) % perSide
	local side = if index <= perSide then -1 else 1
	local spacing = Config.BeltLength / perSide
	local x = (column - (perSide - 1) / 2) * spacing
	local position = Vector3.new(x, 0, side * 42)
	-- Передняя сторона базы (-Z в её координатах) смотрит на дорожку.
	local origin = CFrame.lookAt(position, Vector3.new(x, 0, 0))
	local color = PLOT_COLORS[(index - 1) % #PLOT_COLORS + 1]

	local model = Instance.new("Model")
	model.Name = "Plot" .. index
	part(model, "Floor", Vector3.new(51.8, 1, 43.8), origin * CFrame.new(0, 0.5, 0), Color3.fromRGB(235, 235, 240))
	part(model, "Back", Vector3.new(52, 14, 1), origin * CFrame.new(0, 7, 21.5), color)
	part(model, "Left", Vector3.new(1, 6, 44), origin * CFrame.new(-25.5, 3, 0), color)
	part(model, "Right", Vector3.new(1, 6, 44), origin * CFrame.new(25.5, 3, 0), color)

	local slots = {}
	for i = 1, Config.MaxSlots do
		local col = (i - 1) % 5
		local row = math.floor((i - 1) / 5)
		local at = origin * CFrame.new((col - 2) * 9.5, 1.5, 13 - row * 14)
		slots[i] = part(model, "Slot" .. i, Vector3.new(6, 1, 6), at, Color3.fromRGB(70, 70, 80))
	end

	local board = part(model, "Board", Vector3.new(24, 5, 0.5), origin * CFrame.new(0, 10, 20.7), Color3.fromRGB(25, 25, 35))
	local gui = Instance.new("SurfaceGui")
	gui.Face = Enum.NormalId.Front
	gui.SizingMode = Enum.SurfaceGuiSizingMode.PixelsPerStud
	gui.PixelsPerStud = 40
	gui.Parent = board
	local sign = Instance.new("TextLabel")
	sign.Size = UDim2.fromScale(1, 1)
	sign.BackgroundTransparency = 1
	sign.Font = Enum.Font.FredokaOne
	sign.TextScaled = true
	sign.TextColor3 = Color3.new(1, 1, 1)
	sign.Text = "Свободная база"
	sign.Parent = gui

	local upgrade = part(model, "Upgrade", Vector3.new(5, 1, 5), origin * CFrame.new(20, 1.2, -17), Color3.fromRGB(80, 220, 110), Enum.Material.Neon)
	model.Parent = parent
	return { model = model, home = origin * CFrame.new(0, 4, -14), slots = slots, sign = sign, upgrade = upgrade }
end

function World.build(parent: Instance): { Plot }
	local map = Instance.new("Folder")
	map.Name = "Map"
	part(map, "Ground", Vector3.new(400, 4, 260), CFrame.new(0, -2, 0), Color3.fromRGB(105, 190, 95), Enum.Material.Grass)
	part(map, "Belt", Vector3.new(Config.BeltLength, 1, 12), CFrame.new(0, 0.5, 0), Color3.fromRGB(45, 45, 55))
	for _, z in { -6.5, 6.5 } do
		part(map, "Rail", Vector3.new(Config.BeltLength, 1.4, 1), CFrame.new(0, 0.7, z), Color3.fromRGB(255, 200, 50))
	end
	for _, side in { -1, 1 } do
		part(map, "Gate", Vector3.new(4, 16, 18), CFrame.new(side * (Config.BeltLength / 2 + 2), 8, 0), Color3.fromRGB(60, 40, 100))
	end

	local spawnPoint = Instance.new("SpawnLocation")
	spawnPoint.Anchored = true
	spawnPoint.Size = Vector3.new(8, 1, 8)
	spawnPoint.CFrame = CFrame.new(0, 0.5, 14)
	spawnPoint.Duration = 0
	spawnPoint.Transparency = 1
	spawnPoint.CanCollide = false
	spawnPoint.Parent = map

	local plots = {}
	for i = 1, Config.PlotCount do
		plots[i] = buildPlot(map, i)
	end
	map.Parent = parent
	return plots
end

return World
