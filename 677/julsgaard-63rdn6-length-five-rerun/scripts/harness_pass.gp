default(recover, 0);
require(ok, m) = if(!ok, error(m));
require(1 == 1, "should pass");
print("PASS LINE PRINTED");
