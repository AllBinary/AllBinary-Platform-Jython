# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.game.ag.ai

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InputProbability(object):
    INPUT_PROBABILITY = None

    def _init_fields(self):
        if "likelyhoodIntegerArray" not in vars(self): self.likelyhoodIntegerArray = None
        if "repeatLikelyhoodIntegerArray" not in vars(self): self.repeatLikelyhoodIntegerArray = None
        if "max" not in vars(self): self.max = 0
        if "timeDelayHelper" not in vars(self): self.timeDelayHelper = None
    

    @java_hints(likelyhoodIntegerArray="list[list[int]]", repeatLikelyhoodIntegerArray="list[int]", max="int", timeDelayHelper="TimeDelayHelper")
    def __init__(self, likelyhoodIntegerArray, repeatLikelyhoodIntegerArray, max, timeDelayHelper):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        InputProbability._init_fields(self)
        self.likelyhoodIntegerArray = likelyhoodIntegerArray
        self.repeatLikelyhoodIntegerArray = repeatLikelyhoodIntegerArray
        self.max = max
        self.timeDelayHelper = timeDelayHelper
    

    def getLikelyhoodIntegerArray(self):
        return self.likelyhoodIntegerArray
    

    def getRepeatLikelyhoodIntegerArray(self):
        return self.repeatLikelyhoodIntegerArray
    

    def getMax(self):
        return self.max
    

    def getTimeDelayHelper(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.timeDelayHelper
    

    def toHashtable(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = StdUtil.getInstance().createHashtable()
        hashtable.put(InputProbability.INPUT_PROBABILITY, self)
        return hashtable
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.ABHashtable import ABHashtable


def _InputProbability_INPUT_PROBABILITY():
    from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
    return SmallIntegerSingletonFactory.getInstance().getAt(0)

lazy_static(InputProbability, "INPUT_PROBABILITY", _InputProbability_INPUT_PROBABILITY)

