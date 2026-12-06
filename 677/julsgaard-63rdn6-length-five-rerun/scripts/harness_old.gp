require(ok, m) = if(!ok, error(m));
require(1 == 2, "deliberate failure (old harness, no recover 0)");
print("old harness: line after failed require");
