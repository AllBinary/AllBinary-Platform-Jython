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
# package org.allbinary.game.input.mapping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class GameInputMapping(object):

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.name = StringUtil.getInstance().EMPTY_STRING
        self.gameKey = GameKey.NULL_GAME_KEY
    

    @java_hints(name="str", gameKey="GameKey")
    def __init__(self, name, gameKey):
        from ab.org.allbinary.game.input.GameKey import GameKey
        GameInputMapping._init_fields(self)
        self.setName(name)
        self.setGameKey(gameKey)
    

    @java_hints(gameKey="GameKey")
    def setGameKey(self, gameKey):
        from ab.org.allbinary.game.input.GameKey import GameKey
        self.gameKey = gameKey
    

    def getGameKey(self):
        from ab.org.allbinary.game.input.GameKey import GameKey
        return self.gameKey
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.logic.string.StringUtil import StringUtil


