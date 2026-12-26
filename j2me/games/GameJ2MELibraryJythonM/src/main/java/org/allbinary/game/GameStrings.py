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


class GameStrings(object):
    instance = None

    def _init_fields(self):
        self.PROCESS_TICK = "processTick"
        self.ON_GAME_INITIALIZED = "onGameInitialized"
        self.UPDATESURFACE = "updateSurface"
        self.ON_SET_DISPLAYABLE = "onSetDisplayable"
        self.UNPAUSE = "unPause"
        self.TOGGLE_MENU = "toggleMenu"
        self.SET_GAME_OVER = "setGameOver"
        self.GAME_STATE = "Game State: "
        self.SET_GAME_STATE = "setGameState"
        self.STOP_GAME_CANVAS_RUNNABLE_INTERFACE = "stopGameCanvasRunnableInterface"

    def __init__(self):
        GameStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameStrings.instance


def _GameStrings_instance():
    return GameStrings()

lazy_static(GameStrings, "instance", _GameStrings_instance)

