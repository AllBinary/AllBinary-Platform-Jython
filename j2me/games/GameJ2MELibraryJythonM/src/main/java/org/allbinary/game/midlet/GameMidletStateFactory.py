# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.game.midlet

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameMidletStateFactory(object):
    INSTANCE = None

    def _init_fields(self):
        from ab.org.allbinary.game.state.GameStateFactory import GameStateFactory
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.currentGameState = GameStateFactory.getInstance().NO_GAME_STATE
    

    def __init__(self):
        GameMidletStateFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameMidletStateFactory.INSTANCE
    

    def getCurrentGameState(self):
        from ab.org.allbinary.game.state.GameState import GameState
        return self.currentGameState
    

    @java_hints(currentGameState="GameState")
    def setCurrentGameState(self, currentGameState):
        from ab.org.allbinary.game.state.GameState import GameState
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().CURRENT).append(" GameState: ").append(StringUtil.getInstance().toString(currentGameState))), self, "setCurrentGameState")
        self.currentGameState = currentGameState
# from org.allbinary.game.state.GameState import GameState
# from org.allbinary.game.state.GameStateFactory import GameStateFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels


def _GameMidletStateFactory_INSTANCE():
    return GameMidletStateFactory()

lazy_static(GameMidletStateFactory, "INSTANCE", _GameMidletStateFactory_INSTANCE)

