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
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameTypeFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NULL_GAME_TYPE_ARRAY = [None] * (0)
        self.NONE = GameType(StringUtil.getInstance().NULL_STRING)
        self.SINGLE_PLAYER = GameType("Single Player")
        self.MULTI_PLAYER = GameType("Multi Player")
        self.BOT = GameType("Artificial Player")

    def __init__(self):
        GameTypeFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameTypeFactory.instance
# from org.allbinary.logic.string.StringUtil import StringUtil
from ab.org.allbinary.game.GameType import GameType


def _GameTypeFactory_instance():
    return GameTypeFactory()

lazy_static(GameTypeFactory, "instance", _GameTypeFactory_instance)

