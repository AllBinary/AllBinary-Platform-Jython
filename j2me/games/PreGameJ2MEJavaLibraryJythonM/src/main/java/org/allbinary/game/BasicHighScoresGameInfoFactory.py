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


class BasicHighScoresGameInfoFactory(object):
    SINGLETON = None

    def _init_fields(self):
        self.MULTI_PLAYER_SERVER = GameInfo(GameTypeFactory.getInstance().MULTI_PLAYER, GameMode.SERVER, PlayerTypesFactory.getInstance().PLAYER_TYPE_ONE, 0, 0)
        self.SINGLE_PLAYER_SERVER = GameInfo(GameTypeFactory.getInstance().SINGLE_PLAYER, GameMode.SERVER, PlayerTypesFactory.getInstance().PLAYER_TYPE_ONE, 0, 0)

    def __init__(self):
        BasicHighScoresGameInfoFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return BasicHighScoresGameInfoFactory.SINGLETON
from ab.org.allbinary.game.GameInfo import GameInfo
from ab.org.allbinary.game.GameTypeFactory import GameTypeFactory
from ab.org.allbinary.game.GameMode import GameMode
from ab.org.allbinary.game.PlayerTypesFactory import PlayerTypesFactory


def _BasicHighScoresGameInfoFactory_SINGLETON():
    return BasicHighScoresGameInfoFactory()

lazy_static(BasicHighScoresGameInfoFactory, "SINGLETON", _BasicHighScoresGameInfoFactory_SINGLETON)

