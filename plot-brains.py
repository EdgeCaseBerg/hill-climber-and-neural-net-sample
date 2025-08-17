import matplotlib.pyplot as plt
import matplotlib.animation as animation
import math

CAT_BRAIN = [
[0.13250472377771483, 0.4945679968951554, 0.06501964082894174, -0.0664738805751881], 
[-0.04063421897253128, 0.12604508791725477, 0.22755781772084205, -0.4687670709708922], 
[0.26133804179513687, -0.3085826973726362, 0.012614521751054375, 0.1676995233891334], 
[0.42648298939154605, -0.44000169103606945, 0.12266004559169896, 0.16743205715556775]
]
MOUSE_BRAIN = [
[-0.3362035899107889, -0.1342605933391372, -0.3796011223586543, 0.332984816917802], 
[-0.1491139661173586, -0.1875892554569908, -0.46070767002540436, 0.4777304691273777], 
[-0.1519368436161621, 0.05390387630586646, 0.3554735077229991, 0.1536194539813145], 
[0.4790292487081571, 0.3220015365376646, -0.39164184225756216, 0.4984748889992219]
]

def plot_synapse(axes, brain_matrix):
	nodes = len(brain_matrix)
	angle = 0.0
	angleUpdate = 2 * math.pi / nodes
	positions = []

	for i in range(nodes):
	    x = math.sin(angle)
	    y = math.cos(angle)
	    angle = angle + angleUpdate
	    positions.append([x,y])
	    axes.plot(x, y,'ko',markerfacecolor=[1,1,1],markersize=18)

	for row in range(nodes):
		node_x, node_y = positions[row]

		for col in range(len(brain_matrix[row])):
			weight = brain_matrix[row][col]
			connected_x, connected_y = positions[col]

			line_width = int(10 * math.fabs(weight)) + 1
			color = [0,0,0]
			if weight > 0:
				color = [0.8, 0.8, 0.8]

			axes.plot([node_x, connected_x], [node_y, connected_y], color=color, linewidth = line_width)

fig, (cat_axes, mouse_axes) = plt.subplots(1, 2)
cat_axes.set_title("Cat")
mouse_axes.set_title("Mouse")

plot_synapse(cat_axes, CAT_BRAIN)
plot_synapse(mouse_axes, MOUSE_BRAIN)
plt.subplots_adjust(wspace=0.5)
plt.show()