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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameInputStrings(object):
    instance = None

    def _init_fields(self):
        self.PROCESS_INPUT = "processInput"
        self.KEY_PRESSED = "keyPressed"
        self.KEY_RELEASED = "keyReleased"
        self.KEY_REPEATED = "keyRepeated"
        self.ON_PRESS_GAME_KEY = "onPressGameKeyEvent"
        self.ON_DOWN_GAME_KEY = "onDownGameKeyEvent"
        self.ON_UP_GAME_KEY = "onUpGameKeyEvent"
        self.NO_KEY = "Key Code Not Mapped For Game: "
        self.ADD_KEY_EVENT = "addGameKeyEvent"
        self.REMOVE_KEY_EVENT = "removeGameKeyEvent"
        self.STRAFE_LEFT = "strafeLeft"
        self.STRAFE_RIGHT = "strafeRight"
        self.PROCESS_MOTION_INPUT = "processMotionInput"
        self.UDPATE_CURRENT_TOUCH_INPUT_FACTORY = "updateCurrentTouchInputFactory"
        self.ENABLE_PLAYER_GAME_INPUTS = "Enabling PlayerGameInputs: "
        self.ENABLE_PLAYER_GAME_INPUT = "Enabling PlayerGameInput: "

    def __init__(self):
        GameInputStrings._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameInputStrings.instance


def _GameInputStrings_instance():
    return GameInputStrings()

lazy_static(GameInputStrings, "instance", _GameInputStrings_instance)

