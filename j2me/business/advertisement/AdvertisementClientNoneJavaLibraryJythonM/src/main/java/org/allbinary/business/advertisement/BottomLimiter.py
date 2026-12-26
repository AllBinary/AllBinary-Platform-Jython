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
# package org.allbinary.business.advertisement

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BottomLimiter(object):
    instance = None

    def _init_fields(self):
        if "bottom" not in vars(self): self.bottom = 0
        if "deltaY" not in vars(self): self.deltaY = 0
        if "lower" not in vars(self): self.lower = 0
        if "higher" not in vars(self): self.higher = 0
    

    @staticmethod
    def getInstance():
        return BottomLimiter.instance
    

    def __init__(self):
        BottomLimiter._init_fields(self)
    

    @java_hints(lower="int", higher="int")
    def init(self, lower, higher):
        self.lower = lower
        self.higher = higher
    

    def update(self):
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.game.GameAdState import GameAdState
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        displayInfo = DisplayInfoSingleton.getInstance()
        gameAdState = GameAdStateFactory.getInstance().getCurrentInstance()
        if java_predicate(gameAdState, "isShowingAt"):
            self.deltaY = self.higher
        else:
            self.deltaY = self.lower
        self.bottom = displayInfo.getLastHeight() - self.deltaY
    

    def getDeltaY(self):
        return self.deltaY
    

    def getBottom(self):
        return self.bottom
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


def _BottomLimiter_instance():
    return BottomLimiter()

lazy_static(BottomLimiter, "instance", _BottomLimiter_instance)

