# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.state

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class RaceGameStateFactory(object):
    instance = None

    def _init_fields(self):
        self.START_GAME_STATE = GameStateFactory.getInstance().createGameState("START_GAME_STATE")
        self.YELLOW_LIGHT_GAME_STATE = GameStateFactory.getInstance().createGameState("YELLOW_LIGHT_GAME_STATE")
        self.RED_LIGHT_GAME_STATE = GameStateFactory.getInstance().createGameState("RED_LIGHT_GAME_STATE")

    def __init__(self):
        RaceGameStateFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if RaceGameStateFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            RaceGameStateFactory.instance = RaceGameStateFactory()
        return RaceGameStateFactory.instance
# from org.allbinary.logic.NullUtil import NullUtil
from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory


def _RaceGameStateFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(RaceGameStateFactory, "instance", _RaceGameStateFactory_instance)

