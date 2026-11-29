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
# package org.allbinary.game.state

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameStateFactory(object):
    instance = None

    def _init_fields(self):
        self.index = 0
        self.NO_GAME_STATE = self.createGameState("NO_GAME_STATE")
        self.PLAYING_GAME_STATE = self.createGameState("PLAYING_GAME_STATE")
        self.SHOW_END_RESULT_GAME_STATE = self.createGameState("SHOW_END_RESULT_GAME_STATE")
        self.SHOW_HIGH_SCORE_GAME_STATE = self.createGameState("SHOW_HIGH_SCORE_GAME_STATE")
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameStateFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            GameStateFactory.instance = GameStateFactory()
        return GameStateFactory.instance
    

    def __init__(self):
        GameStateFactory._init_fields(self)
    

    def createGameState(self, name):
        from ab.org.allbinary.game.state.GameState import GameState
        return GameState(name, ((setattr(self, "index", self.index + 1) or self.index) - 1))
# from org.allbinary.logic.NullUtil import NullUtil


def _GameStateFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameStateFactory, "instance", _GameStateFactory_instance)

