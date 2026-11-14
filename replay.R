# Same recipe as replay.py, in base R:
#   set.seed(0); runif(21)  (21 draws, not found in the sheet); then runif(20, 0.2, 1) = Ratio of the Tgd17 rows.
# Run from this folder: Rscript replay.R
f    <- list.files(".", pattern = "^Nature-Communications-.*\\.csv$")[1]
data <- read.csv(f, check.names = FALSE, stringsAsFactors = FALSE)
t17  <- data[data[["Tgd.Subtypes"]] == "Tgd17", ]

set.seed(0)
invisible(runif(21))
gen <- runif(20, 0.2, 1)

set.seed(0)
stream <- runif(41)
stopifnot(identical(gen, 0.2 + 0.8 * stream[22:41]))      # the two spellings give the same numbers

hit <- as.numeric(sprintf("%.15g", gen)) == t17$Ratio
for (i in seq_along(gen)) if (!hit[i]) cat(sprintf("MISMATCH row %d age %s: published %s, generated %.17g\n",
                                                    t17$sheet_row[i], t17$Age[i], t17$Ratio[i], gen[i]))
cat(sprintf("%d of %d claimed Ratio values (Tgd17 rows) reproduced at the printed precision (15 significant digits) in R\n",
            sum(hit), length(hit)))
quit(status = if (all(hit)) 0 else 1)
