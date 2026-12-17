# ===================================================
# NOTE: UPDATE THIS FILE TO WORK WITH THE GAME LATER.
# ===================================================

import random
random.seed(42)

class GA:
    # ============================= HELPER FUNCTIONS =============================
    def initChromosome(self, chromosome: list[int]) -> list[int]:
        chromosomeLength = len(chromosome)
        for geneIndex in range(chromosomeLength):
            chromosome[geneIndex] = random.randint(0, 1)
        return chromosome.copy()
    

    # fitness functions are specific to the problem and representation of states
    def fitnessFunction(self, chromosome: list[int]) -> int:
        return sum(chromosome)
    # ============================================================================
    
    def __init__(self, geneCount: int, populationSize: int):
        self.geneCount = geneCount
        self.populationSize = populationSize
        self.population = dict()
        self.totalFitness = 0

        # initialize each chromosome with random gene (value of 0 or 1), assign it's fitness value and store it in population dict
        for i in range(populationSize):
            uninitializedChromosome = [0] * geneCount
            randomChromosome = self.initChromosome(uninitializedChromosome)
            randomChromosomeFitness = self.fitnessFunction(randomChromosome)
            self.population[i] = (randomChromosome, randomChromosomeFitness)
            self.totalFitness += randomChromosomeFitness


    # pretty self explanatory
    def updatePopulationFitness(self) -> None:
        self.totalFitness = 0
        for index, (chromosome, _) in self.population.items():
            chromosomeFitness = self.fitnessFunction(chromosome)
            self.population[index] = (chromosome, chromosomeFitness)
            self.totalFitness += chromosomeFitness


    # the roulette wheel uses discretized probabilities rather than a continuous probability distribution
    def selectParentsDiscrete(self) -> None:
        wheelSize = self.populationSize * 5 # the actual wheel size drifts above and below this number (rounding is to blame)
        rouletteWheel = []

        for index, (_, chromosomeFitness) in self.population.items():
            wheelSlicesAllocated = max(1, round(wheelSize * chromosomeFitness / self.totalFitness))

            if wheelSlicesAllocated > 0:
                for _ in range(wheelSlicesAllocated):
                    rouletteWheel.append(index)

        parentIndices = []

        for _ in range(self.populationSize):
            parentIndices.append(random.choice(rouletteWheel))

        newGeneration = dict()

        for i in range(self.populationSize):
            survivorChromosomeTuple = self.population[parentIndices[i]]
            newGeneration[i] = survivorChromosomeTuple

        self.population = newGeneration


    def generateChildren(self, crossoverProbability: float) -> None:
        maxPairs = self.populationSize // 2
        numberOfPairs = min(round(crossoverProbability * self.populationSize / 2), maxPairs)

        chromosomeIndices = list(self.population.keys())
        random.shuffle(chromosomeIndices)

        for i in range(0, numberOfPairs * 2, 2):
            idx1, idx2 = chromosomeIndices[i], chromosomeIndices[i + 1]
            parent1, parent2 = self.population[idx1][0], self.population[idx2][0]

            crossoverPoint = random.randint(1, self.geneCount - 1)
            child1 = parent1[:crossoverPoint] + parent2[crossoverPoint:]
            child2 = parent2[:crossoverPoint] + parent1[crossoverPoint:]

            self.population[idx1] = (child1, 0)
            self.population[idx2] = (child2, 0)


    def mutateChildren(self, mutationProbability: float) -> None:
        numberOfGenesToMutate = round(mutationProbability * self.populationSize * self.geneCount)
        chromosomeIndices = list(self.population.keys())
        for _ in range(numberOfGenesToMutate):
            chosenChromosomeIndex = random.choice(chromosomeIndices)
            chosenGeneIndex = random.choice(range(self.geneCount))

            (chosenChromosome, _) = self.population[chosenChromosomeIndex]
            chosenGene = chosenChromosome[chosenGeneIndex]

            if chosenGene == 1:
                chosenChromosome[chosenGeneIndex] = 0
            elif chosenGene == 0:
                chosenChromosome[chosenGeneIndex] = 1
    
if __name__ == "__main__":
    geneCount = 8
    populationSize = 10

    crossoverProbability = 0.8
    mutationProbability = 0.03

    generation = 0
    algo = GA(geneCount, populationSize)

    idealHeuristicValue = geneCount
    idealHeuristicFound = False
    while idealHeuristicFound == False:
        generation += 1
        print(f"Generation: {generation}")

        algo.selectParentsDiscrete()
        algo.generateChildren(crossoverProbability)
        algo.mutateChildren(mutationProbability)
        algo.updatePopulationFitness()

        print(list(algo.population.values()), "\n")

        idealHeuristicFound = False
        for chromosome, chromosomeFitness in algo.population.values():
            if chromosomeFitness == idealHeuristicValue:
                idealHeuristicFound = True

    print("Found Ideal Chromosome.")