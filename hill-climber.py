import random
import matplotlib.pyplot as plt
import matplotlib

def fitness_of_genome(genome):
  fitness = 0
  for gene in genome:
    fitness += gene
  return fitness / len(genome)

def mutate_genome(genome, probability):
  child = genome.copy()
  for gene_index in range(0, len(child)):
  	if random.random() < probability:
  		child[gene_index] = random.random()
  return child;

def next_generation(parent):
  child = mutate_genome(parent, 0.05)
  parent_is_proud = fitness_of_genome(child) > fitness_of_genome(parent)
  if parent_is_proud:
    return child
  else:
    return parent

parent = [0,0,0,0,0,0,0,0]
child = mutate_genome(parent, 0.05)
print(parent)
print(child)

print(fitness_of_genome([0,0,0,0,0,0,0,0]))
print(fitness_of_genome([1,1,1,1,1,1,1,1]))

fitness_over_time = [0] * 1000

fitness_over_time[0] = fitness_of_genome(parent)
for i in range(1, 1000):
  parent = next_generation(parent)
  fitness_over_time[i] = fitness_of_genome(parent)

print(fitness_of_genome(parent))
print(parent)

plt.plot(fitness_over_time, 'b-')
plt.xlabel("Generation")
plt.ylabel("Fitness")
# plt.savefig("foo")
plt.show()