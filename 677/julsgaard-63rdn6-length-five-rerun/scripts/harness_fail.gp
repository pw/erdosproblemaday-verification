default(recover, 0);
require(ok, m) = if(!ok, error(m));
require(1 == 2, "deliberate failure");
print("SHOULD NOT PRINT: after failed require");
