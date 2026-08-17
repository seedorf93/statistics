# ============================================================================
# QUICK COPULA TAIL DEPENDENCE DEMO (5 Assets only - fast!)
# ============================================================================
#
# Simplified version that runs in < 30 seconds
# Shows the key concept: Correlation increases in crisis scenarios
#
# ============================================================================

# Set working directory to MarketRisk folder
setwd("c:/Users/JanDaumann/source/repos/CIG Quantitative Calculations/RiskManagementAtChartered/MarketRisk")

library(copula)
library(MASS)

# ============================================================================
# CONFIGURATION
# ============================================================================

N_ASSETS <- 10  # Change this to analyze different number of assets (max 20)

# ============================================================================
# LOAD DATA AND SELECT ASSETS
# ============================================================================

cat("\n##############################################################\n")
cat("# COPULA TAIL DEPENDENCE - QUICK DEMO (", N_ASSETS, " Assets)          #\n", sep="")
cat("##############################################################\n\n")

load("output/var_model_results.RData")
returns <- equity_data$returns[, 1:N_ASSETS]  # Select first N_ASSETS

cat("✓ Loaded", nrow(returns), "scenarios for", ncol(returns), "assets\n")
cat("  Assets:", paste(colnames(returns), collapse=", "), "\n\n")

# ============================================================================
# STEP 1: SHOW CORRELATION BREAKDOWN EMPIRICALLY
# ============================================================================

cat("==============================================================\n")
cat("EMPIRICAL CORRELATION BREAKDOWN ANALYSIS\n")
cat("==============================================================\n\n")

# Normal scenarios (median 50%)
normal_scenarios <- returns[, 1] > quantile(returns[, 1], 0.25) &
                    returns[, 1] < quantile(returns[, 1], 0.75)
normal_returns <- returns[normal_scenarios, ]
cor_normal <- cor(normal_returns)

cat("NORMAL scenarios (25%-75% quantile):\n")
cat("  Avg correlation:", round(mean(cor_normal[upper.tri(cor_normal)]), 3), "\n\n")

# Crisis scenarios (bottom 5%)
crisis_threshold <- quantile(returns[, 1], 0.05)
crisis_scenarios <- returns[, 1] < crisis_threshold
crisis_returns <- returns[crisis_scenarios, ]
cor_crisis <- cor(crisis_returns)

cat("CRISIS scenarios (bottom 5%):\n")
cat("  Avg correlation:", round(mean(cor_crisis[upper.tri(cor_crisis)]), 3), "\n\n")

increase_pct <- (mean(cor_crisis[upper.tri(cor_crisis)]) /
                 mean(cor_normal[upper.tri(cor_normal)]) - 1) * 100

cat("→ Correlation increases by", round(increase_pct, 0), "% in crises!\n\n")

# Show matrices
cat("Normal correlation matrix:\n")
print(round(cor_normal, 2))
cat("\n")

cat("Crisis correlation matrix:\n")
print(round(cor_crisis, 2))
cat("\n\n")

# ============================================================================
# STEP 2: FIT GAUSSIAN COPULA (NO tail dependence)
# ============================================================================

cat("==============================================================\n")
cat("FITTING GAUSSIAN COPULA (baseline - no tail dependence)\n")
cat("==============================================================\n\n")

# Transform to uniform margins using empirical CDF
U <- pobs(returns)

# Fit Gaussian copula
gaussian_cop <- fitCopula(
  normalCopula(dim = N_ASSETS, dispstr = "un"),
  data = U,
  method = "ml"
)

rho_gaussian <- p2P(coef(gaussian_cop), d = N_ASSETS)
cat("✓ Gaussian copula fitted\n")
cat("  Avg correlation:", round(mean(rho_gaussian[upper.tri(rho_gaussian)]), 3), "\n\n")

# ============================================================================
# STEP 3: FIT STUDENT-T COPULA (WITH tail dependence)
# ============================================================================

cat("==============================================================\n")
cat("FITTING STUDENT-T COPULA (captures tail dependence)\n")
cat("==============================================================\n\n")

# Fit t-Copula
n_corr_params <- N_ASSETS * (N_ASSETS - 1) / 2
t_cop <- fitCopula(
  tCopula(dim = N_ASSETS, dispstr = "un", df = 4, df.fixed = FALSE),
  data = U,
  method = "ml",
  optim.method = "BFGS",
  estimate.variance = FALSE  # Faster
)

rho_t <- p2P(coef(t_cop)[1:n_corr_params], d = N_ASSETS)
df_t <- tail(coef(t_cop), 1)

cat("✓ Student-t copula fitted\n")
cat("  Avg correlation:", round(mean(rho_t[upper.tri(rho_t)]), 3), "\n")
cat("  Degrees of freedom (ν):", round(df_t, 2), "\n")
cat("  → Low ν means STRONG tail dependence!\n\n")

# Calculate tail dependence coefficient
lambda <- 2 * pt(-sqrt((df_t + 1) * (1 - mean(rho_t[upper.tri(rho_t)])) /
                        (1 + mean(rho_t[upper.tri(rho_t)]))), df = df_t + 1)

cat("  Tail dependence λ:", round(lambda, 3), "\n")
cat("  → λ ≈ 0: Independent in tails (Gaussian)\n")
cat("  → λ ≈ 1: Perfect tail dependence (all crash together)\n\n")

# ============================================================================
# STEP 4: SIMULATE AND COMPARE VAR
# ============================================================================

cat("==============================================================\n")
cat("VAR COMPARISON: GAUSSIAN VS STUDENT-T COPULA\n")
cat("==============================================================\n\n")

set.seed(123)
n_sim <- 5000

# Equal weights portfolio
weights <- rep(1/N_ASSETS, N_ASSETS)

# --- Simulate from Gaussian Copula ---
cat("Simulating from Gaussian copula...\n")
gaussian_sim <- rCopula(n_sim, normalCopula(param = P2p(rho_gaussian), dim = N_ASSETS, dispstr = "un"))

# Transform back to returns (using empirical quantiles)
returns_gaussian <- matrix(NA, nrow = n_sim, ncol = N_ASSETS)
for (i in 1:N_ASSETS) {
  returns_gaussian[, i] <- quantile(returns[, i], probs = gaussian_sim[, i])
}

portfolio_returns_gaussian <- returns_gaussian %*% weights
var_99_gaussian <- -quantile(portfolio_returns_gaussian, 0.01)

cat("✓ Gaussian VaR (99%):", round(var_99_gaussian * 100, 3), "%\n\n")

# --- Simulate from t-Copula ---
cat("Simulating from Student-t copula...\n")
t_sim <- rCopula(n_sim, tCopula(param = P2p(rho_t), dim = N_ASSETS, dispstr = "un", df = df_t))

returns_t <- matrix(NA, nrow = n_sim, ncol = N_ASSETS)
for (i in 1:N_ASSETS) {
  returns_t[, i] <- quantile(returns[, i], probs = t_sim[, i])
}

portfolio_returns_t <- returns_t %*% weights
var_99_t <- -quantile(portfolio_returns_t, 0.01)

cat("✓ t-Copula VaR (99%):", round(var_99_t * 100, 3), "%\n\n")

# ============================================================================
# FINAL RESULT
# ============================================================================

cat("==============================================================\n")
cat("KEY RESULT\n")
cat("==============================================================\n\n")

cat("Gaussian Copula VaR (99%):  ", round(var_99_gaussian * 100, 3), "%\n")
cat("t-Copula VaR (99%):         ", round(var_99_t * 100, 3), "%\n")
cat("Difference:                  ", round((var_99_t / var_99_gaussian - 1) * 100, 1), "%\n\n")

if (var_99_t > var_99_gaussian) {
  cat("→ t-Copula VaR is", round((var_99_t / var_99_gaussian - 1) * 100, 0),
      "% HIGHER due to tail dependence!\n")
} else {
  cat("→ Similar VaR (tail dependence not strong in this sample)\n")
}

cat("\n==============================================================\n")
cat("INTERPRETATION FOR PRODUCTION\n")
cat("==============================================================\n\n")

cat("1. Historical correlation underestimates crisis correlation\n")
cat("2. Gaussian copula assumes correlation constant → VaR zu niedrig\n")
cat("3. t-Copula captures that assets crash together → VaR höher\n")
cat("4. For production: Use t-Copula OR apply correlation overlay\n\n")

cat("Empfehlung:\n")
cat("- Short-term: Multiply historical VaR by", round(var_99_t / var_99_gaussian, 2), "\n")
cat("- Long-term: Fit t-Copula monatlich und simuliere daraus\n\n")

cat("##############################################################\n")
cat("# DEMO COMPLETE                                              #\n")
cat("##############################################################\n\n")
