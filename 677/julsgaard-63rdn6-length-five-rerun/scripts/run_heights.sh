#!/bin/bash
S=$HOME/MathDyad/subs-1206/P677/scripts/run_gp.sh
R="genus_two_ranks/verify_677_genus2_ranks.gp genus_two_ranks/verify_677_genus2_collision_classes.gp"
$S height2-three_halves 2400 $R cusp_bounds/verify_677_ratio_three_halves_height.gp
$S height2-four 2400 $R cusp_bounds/verify_677_ratio_four_local.gp cusp_bounds/verify_677_ratio_four_height.gp
$S height2-six 2400 $R cusp_bounds/verify_677_ratio_six_height.gp
$S height2-two 2400 $R cusp_bounds/verify_677_ratio_two_height.gp
$S height2-twelve 2400 $R cusp_bounds/verify_677_ratio_twelve_local.gp cusp_bounds/verify_677_ratio_twelve_height.gp
echo done > $HOME/MathDyad/subs-1206/P677/logs/heights2.done
