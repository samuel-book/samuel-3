# Causal discovery methods from R packages, called by run_r() in method_runner.py
# Usage: Rscript r_methods.R <method> <folder> <seed>; reads data.csv and steps.csv, writes graph.csv
args <- commandArgs(trailingOnly = TRUE)
method <- args[1]; folder <- args[2]; set.seed(as.integer(args[3]))
data <- read.csv(file.path(folder, "data.csv"))
steps <- read.csv(file.path(folder, "steps.csv"))
variables <- names(data)

as_categories <- function(d) as.data.frame(lapply(d, function(v) factor(v, levels = sort(unique(v)))))

# Pairs that would make a later variable cause an earlier one
against_time <- function() {
  pairs <- expand.grid(from = variables, to = variables, stringsAsFactors = FALSE)
  earliest <- setNames(as.numeric(steps$earliest), steps$name)
  latest <- setNames(as.numeric(steps$latest), steps$name)
  pairs[earliest[pairs$from] > latest[pairs$to], ]
}

if (method %in% c("mmhc", "tabu", "tabu_bootstrap", "tabu_time", "tabu_time_bootstrap", "tabu_time_linear")) {
  suppressPackageStartupMessages(library(bnlearn))
  d <- as_categories(data)
  blacklist <- if (grepl("time", method)) against_time() else NULL
  if (method == "mmhc") {
    net <- mmhc(d, restrict.args = list(alpha = 0.01), maximize.args = list(score = "bde", iss = 10))
  } else if (grepl("bootstrap", method)) {
    strength <- boot.strength(d, R = 100, algorithm = "tabu",
                              algorithm.args = list(score = "bde", iss = 10, blacklist = blacklist))
    net <- averaged.network(strength, threshold = 0.85)
    net <- if (is.null(blacklist)) net else { net$learning$blacklist <- as.matrix(blacklist); net }
  } else if (method == "tabu_time_linear") {
    net <- tabu(as.data.frame(lapply(data, as.numeric)), score = "bic-g", blacklist = blacklist)
  } else {
    net <- tabu(d, score = "bde", iss = 10, blacklist = blacklist)
  }
  # Show as undirected any link whose direction the data cannot settle (keeping the time order where given)
  graph <- if (directed(net)) amat(cpdag(net, wlbl = !is.null(blacklist))) else amat(net)
} else if (method %in% c("ges_standard", "ges_stricter")) {
  # GES from pcalg: the same search and score as causal-learn's version, but fast enough for 40 variables
  suppressPackageStartupMessages(library(pcalg))
  weight <- if (method == "ges_standard") 0.5 else 1
  found <- ges(new("GaussL0penObsScore", as.matrix(data), lambda = weight * log(nrow(data))))$essgraph
  graph <- as(found, "matrix") * 1L
  dimnames(graph) <- list(variables, variables)
} else if (method %in% c("order_mcmc_linear", "order_mcmc_categories")) {
  suppressPackageStartupMessages(library(BiDAG))
  if (method == "order_mcmc_linear") {
    score <- scoreparameters("bge", as.matrix(data))
  } else {
    d <- as.data.frame(lapply(data, function(v) as.integer(factor(v)) - 1L))
    score <- scoreparameters("bdecat", d, bdecatpar = list(chi = 10, edgepf = 2))
  }
  if (method == "order_mcmc_linear" && ncol(data) > 20) {
    # The default search lets a variable have more candidate parents than the software can handle here. Each variable
    # is limited to the 12 with the strongest partial correlations, plus any one other (the plus1 option).
    most <- 12
    partial <- abs(cov2cor(solve(cor(data)))); diag(partial) <- 0
    space <- apply(partial, 2, function(v) (rank(-v, ties.method = "first") <= most) * 1L)
    dimnames(space) <- list(variables, variables)
    search <- learnBN(score, algorithm = "order", startspace = space, plus1 = TRUE, hardlimit = most, scoreout = TRUE)
  } else {
    search <- learnBN(score, algorithm = "orderIter", scoreout = TRUE)
  }
  sample <- sampleBN(score, algorithm = "order", scoretable = getSpace(search))
  chance <- as.matrix(edgep(sample, pdag = TRUE, burnin = 0.2))
  graph <- (chance > 0.5) * 1L
  dimnames(graph) <- list(variables, variables)
} else stop("Unknown method: ", method)

graph <- graph[variables, variables]
write.csv(graph, file.path(folder, "graph.csv"))
