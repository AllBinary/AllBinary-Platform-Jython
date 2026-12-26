# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class NullRotationAnimation(RotationAnimation):
    

    @staticmethod
    @java_hints(angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def createTotalAngle(angleInfo, totalAngle, animationBehavior):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        return NullRotationAnimation(angleInfo, CircularIndexUtil.createInstance(java_divide(totalAngle, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)
    

    @staticmethod
    @java_hints(animationBehavior="AnimationBehavior")
    def createQuarter(animationBehavior):
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        return NullRotationAnimation(AngleInfo.getInstance(AngleFactory.getInstance().QUARTER_TOTAL_ANGLE), CircularIndexUtil.createInstance(4), animationBehavior)
    

    @java_hints(angleInfo="AngleInfo", circularIndexUtil="CircularIndexUtil", animationBehavior="AnimationBehavior")
    def __init__(self, angleInfo, circularIndexUtil, animationBehavior):
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(NullRotationAnimation, self).__init__(angleInfo, circularIndexUtil, animationBehavior)
    

    # throws Exception
    def getAnimationSize(self):
        return 0
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


