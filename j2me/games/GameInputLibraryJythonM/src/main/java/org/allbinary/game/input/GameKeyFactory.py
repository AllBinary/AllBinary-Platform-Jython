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


class GameKeyFactory(object):
    instance = None

    def _init_fields(self):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.NONE = GameKey(((((InputFactory.getInstance().MAX - 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "None")
        self.UP = GameKey(Canvas.UP, CommonPhoneStrings.getInstance().UP)
        self.DOWN = GameKey(Canvas.DOWN, CommonPhoneStrings.getInstance().DOWN)
        self.LEFT = GameKey(Canvas.LEFT, CommonPhoneStrings.getInstance().LEFT)
        self.RIGHT = GameKey(Canvas.RIGHT, CommonPhoneStrings.getInstance().RIGHT)
        self.KEY_POUND = GameKey(Canvas.KEY_POUND, "POUND")
        self.KEY_STAR = GameKey(Canvas.KEY_STAR, "STAR")
        self.KEY_NUM0 = GameKey(Canvas.KEY_NUM0, CommonPhoneStrings.getInstance().ZERO)
        self.KEY_NUM1 = GameKey(Canvas.KEY_NUM1, CommonPhoneStrings.getInstance().ONE)
        self.KEY_NUM2 = GameKey(Canvas.KEY_NUM2, CommonPhoneStrings.getInstance().TWO)
        self.KEY_NUM3 = GameKey(Canvas.KEY_NUM3, CommonPhoneStrings.getInstance().THREE)
        self.KEY_NUM4 = GameKey(Canvas.KEY_NUM4, CommonPhoneStrings.getInstance().FOUR)
        self.KEY_NUM5 = GameKey(Canvas.KEY_NUM5, CommonPhoneStrings.getInstance().FIVE)
        self.KEY_NUM6 = GameKey(Canvas.KEY_NUM6, CommonPhoneStrings.getInstance().SIX)
        self.KEY_NUM7 = GameKey(Canvas.KEY_NUM7, CommonPhoneStrings.getInstance().SEVEN)
        self.KEY_NUM8 = GameKey(Canvas.KEY_NUM8, CommonPhoneStrings.getInstance().EIGHT)
        self.KEY_NUM9 = GameKey(Canvas.KEY_NUM9, CommonPhoneStrings.getInstance().NINE)
        self.GAME_A = GameKey(Canvas.GAME_A, "Game A")
        self.GAME_B = GameKey(Canvas.GAME_B, "Game B")
        self.GAME_C = GameKey(Canvas.GAME_C, "Game C")
        self.GAME_D = GameKey(Canvas.GAME_D, "Game D")
        self.FIRE = GameKey(Canvas.FIRE, CommonPhoneStrings.getInstance().FIRE)
        self.LEVEL_DOWN = GameKey(((((Canvas.KEY_NUM9 + 1) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Cheat Level Up")
        self.LEVEL_UP = GameKey(((((Canvas.KEY_NUM9 + 2) + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Cheat Level Down")

    def __init__(self):
        GameKeyFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameKeyFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            GameKeyFactory.instance = GameKeyFactory()
        return GameKeyFactory.instance
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
from ab.org.allbinary.game.input.GameKey import GameKey
from ab.org.allbinary.game.input.InputFactory import InputFactory


def _GameKeyFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameKeyFactory, "instance", _GameKeyFactory_instance)

