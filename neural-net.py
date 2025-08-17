import math
import random
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def create_fully_connected_network_layer(number_of_neurons):
  rows = []
  for r in range(number_of_neurons):
    columns = [0] * number_of_neurons
    rows.append(columns)
  return rows

def perturb_layer(layer_matrix, with_probability):
  perturbed_layer = [0] * len(layer_matrix)
  for row in range(len(layer_matrix)):
    perturbed_layer[row] = [0] * len(layer_matrix[row])    
    for col in range(len(layer_matrix[row])):
      if random.random() < with_probability:
        perturbed_layer[row][col] = random.random() - 0.5
      else:
        perturbed_layer[row][col] = layer_matrix[row][col]
  return perturbed_layer

def input_vector(number_of_neurons):
  return [0] * number_of_neurons

def apply_input_to_layer(input_vector, layer_matrix):
  if len(layer_matrix) == 0:
    raise 'Matrix is empty'

  output_vector = []
  for i in range(len(input_vector)):
    input_value = input_vector[i]
    weighted_sum = 0
    synapses_to_vertix_i = layer_matrix[i]
    for incoming_edge_index in range(len(synapses_to_vertix_i)):
      weight = synapses_to_vertix_i[incoming_edge_index]
      weighted_sum += input_value * weight
    output_vector.append(weighted_sum)
  return output_vector

def sigmoid(x, max_y, growth_rate, midpoint):
	return max_y / (1 + pow(math.e, - growth_rate * (x - midpoint) ) )

def logistic_function(x):
	return sigmoid(x, 1, 1, 0)

def manhatten_distance(cat_x, cat_y, mouse_x, mouse_y):
  dx = math.fabs(cat_x - mouse_x)
  dy = math.fabs(cat_y - mouse_y)
  return dx + dy

def cat_fitness(cat_x, cat_y, mouse_x, mouse_y, world_x_limit, world_y_limit):
  cat_to_mouse_distance = manhatten_distance(cat_x, cat_y, mouse_x, mouse_y)
  max_distance = world_x_limit + world_y_limit
  return max_distance - cat_to_mouse_distance

def mouse_fitness(cat_x, cat_y, mouse_x, mouse_y):
  cat_to_mouse_distance = manhatten_distance(cat_x, cat_y, mouse_x, mouse_y)
  return cat_to_mouse_distance

# Don't mind the globals. They make life easier.
world_x_limit = 2
world_y_limit = 2

cat_x = random.uniform(0, world_x_limit)
cat_y = random.uniform(0, world_y_limit)
cat_velocity = [random.random(), random.random()]

mouse_x = random.uniform(0, world_x_limit)
mouse_y = random.uniform(0, world_y_limit)
mouse_velocity = [random.random(), random.random()]

cat_score = cat_fitness(cat_x, cat_y, mouse_x, mouse_y, world_x_limit, world_y_limit)
mouse_score = mouse_fitness(cat_x, cat_y, mouse_x, mouse_y)

cat_scores = [0]
mouse_scores = [0]

# initialize with heavy randomization
cat_brain = create_fully_connected_network_layer(4)
cat_brain = perturb_layer(cat_brain, 0.5)
mouse_brain = create_fully_connected_network_layer(4)
mouse_brain = perturb_layer(mouse_brain, 0.5)


def start_locations():
  global cat_x, cat_y, mouse_x, mouse_y
  cat_x = random.uniform(0, world_x_limit)
  cat_y = random.uniform(0, world_y_limit)
  mouse_x = random.uniform(0, world_x_limit)
  mouse_y = random.uniform(0, world_y_limit)

def score_creatures():
  cat_score = cat_fitness(cat_x, cat_y, mouse_x, mouse_y, world_x_limit, world_y_limit)
  mouse_score = mouse_fitness(cat_x, cat_y, mouse_x, mouse_y)
  return cat_score, mouse_score

def brain_tick():
  global cat_velocity, mouse_velocity

  cat_inputs = [cat_x, cat_y, mouse_x, mouse_y]
  pre_activated_output = apply_input_to_layer(cat_inputs, cat_brain)

  # -0.5 to give range of [-0.5, 0.5]
  dx_velocity = logistic_function(pre_activated_output[0]) - 0.5
  dy_velocity = logistic_function(pre_activated_output[1]) - 0.5
  cat_velocity[0] += dx_velocity
  cat_velocity[1] += dy_velocity

  mouse_inputs = [cat_x, cat_y, mouse_x, mouse_y]
  pre_activated_output = apply_input_to_layer(mouse_inputs, mouse_brain)

  dx_velocity = logistic_function(pre_activated_output[0]) - 0.5
  dy_velocity = logistic_function(pre_activated_output[1]) - 0.5
  mouse_velocity[0] += dx_velocity
  mouse_velocity[1] += dy_velocity

def clamp_to_world(x, y):
  new_x = max(0, min(world_x_limit, x))
  new_y = max(0, min(world_y_limit, y))
  return (new_x, new_y)

def world_tick():
  brain_tick()
  global cat_x, cat_y, mouse_x, mouse_y
  cat_x += cat_velocity[0]
  cat_y += cat_velocity[1]
  cat_x, cat_y = clamp_to_world(cat_x, cat_y)

  mouse_x += mouse_velocity[0]
  mouse_y += mouse_velocity[1]
  mouse_x, mouse_y = clamp_to_world(mouse_x, mouse_y)


generations = 1000
ticks_per_simulation = 50
cat_mutation_rate = 0.05
mouse_mutation_rate = 0.10
last_animation_frames = []
best_mouse_frames = []
best_cat_frames   = []

for i in range(generations):
  # The cat and mouse start somewhere random on the map
  start_locations()
  cat_velocity = [0, 0]
  mouse_velocity = [0, 0]
  last_animation_frames = []
  
  for _ in range(ticks_per_simulation):
  	last_animation_frames.append(
  		[cat_x, cat_y,
  		mouse_x, mouse_y]
  	)
  	world_tick()

  cat_score = cat_fitness(cat_x, cat_y, mouse_x, mouse_y, world_x_limit, world_y_limit)
  cat_scores.append(cat_score)
  if cat_scores[i] < cat_scores[i + 1]:
  	best_cat_frames = last_animation_frames
  else:
  	cat_brain = perturb_layer(cat_brain, cat_mutation_rate)

  mouse_score = mouse_fitness(cat_x, cat_y, mouse_x, mouse_y)
  mouse_scores.append(mouse_score)
  if mouse_scores[i] < mouse_scores[i + 1]:
  	best_mouse_frames = last_animation_frames
  else:
  	mouse_brain = perturb_layer(mouse_brain, mouse_mutation_rate)



def show_result_in_graph():
  # Let's have a plot that shows the cat and mouse, and their individual fitnesses
  fig, (world_axes, fitness_axes, fitness_over_time_axes) = plt.subplots(1, 3)
  
  world_axes.set_title("World")
  world_axes.set_xlim([0, world_x_limit])
  world_axes.set_ylim([0, world_y_limit])
  cat_scatter = world_axes.scatter([cat_x], [cat_y], marker="o", c="#ff0000")
  mouse_scatter = world_axes.scatter([mouse_x], [mouse_y], marker="o", c="#00ff00")
  
  fitness_axes.set_title("Score")
  fitness_axes.set_ylabel("Fitness")
  fitness_axes.set_ylim([0, world_y_limit + world_x_limit])
  barchart = fitness_axes.bar(['Cat', 'Mouse'], [cat_score, mouse_score], align="center")

  fitness_over_time_axes.plot(cat_scores, "-r", label="cat")
  fitness_over_time_axes.plot(mouse_scores, "-g", label="mouse")
  
  
  plt.subplots_adjust(wspace=0.5)
  frames = best_cat_frames + best_mouse_frames
  def animate(frame):
      cat_x, cat_y, mouse_x, mouse_y = frames[frame]
  
      # There is probably a better way to do this.
      cat_scatter.set_offsets([[cat_x, cat_y]])
      mouse_scatter.set_offsets([[mouse_x, mouse_y]])
  
      # Bar charts are weird.
      cat_score = cat_fitness(cat_x, cat_y, mouse_x, mouse_y, world_x_limit, world_y_limit)
      mouse_score = mouse_fitness(cat_x, cat_y, mouse_x, mouse_y)
      for i, bar in enumerate(barchart):
      	bar.set_height([cat_score, mouse_score][i])
  
      return (cat_scatter, mouse_scatter, barchart)
  
  
  ani = animation.FuncAnimation(fig, animate, repeat=True, frames=len(frames), interval=200)
  plt.show()
  fig.savefig("cat_and_mouse_plot_sample1")
  writer = animation.PillowWriter(fps=15,
                                metadata=dict(artist='Me'),
                                bitrate=1800)
  ani.save('scatter.gif', writer=writer)

  print("CAT BRAIN:")
  print(cat_brain)
  print("MOUSE BRAIN:")
  print(mouse_brain)

# show_result_in_graph()
