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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AdConfiguration(object):

    def _init_fields(self):
        if "INNERACTIVE" not in vars(self): self.INNERACTIVE = None
        if "LEADBOLT" not in vars(self): self.LEADBOLT = None
        if "ADMOB" not in vars(self): self.ADMOB = None
    

    @java_hints(advertIdArray="list[object]")
    def __init__(self, advertIdArray):
        AdConfiguration._init_fields(self)
        self.INNERACTIVE = advertIdArray[0]
        self.ADMOB = advertIdArray[1]
        self.LEADBOLT = advertIdArray[2]
    

    def getValidAdSpots(self):
        from ab.org.allbinary.direction.Direction import Direction
        return [None] * (0)
    

    @java_hints(gameState="GameState")
    def process(self, gameState):
        from ab.org.allbinary.game.state.GameState import GameState
        pass
    

    @java_hints(state="int")
    def processDemo(self, state):
        pass
    

    def setShowAds(self):
        pass
    

    @java_hints(showAds="bool")
    def setToggleAds(self, showAds):
        pass
    

    def isShowAds(self):
        return True
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.game.state.GameState import GameState


