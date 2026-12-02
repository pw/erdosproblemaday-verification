import Erdos949Regular
import FormalConjectures.ErdosProblems.«949»
-- negative control: the regular-case theorem must NOT prove FC's statement without the hypothesis
example : type_of% @Erdos949.erdos_949 := Erdos949Regular.erdos_949_of_isRegular
