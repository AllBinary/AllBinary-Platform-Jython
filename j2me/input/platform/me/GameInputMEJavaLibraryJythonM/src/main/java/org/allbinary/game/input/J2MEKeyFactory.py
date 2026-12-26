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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class J2MEKeyFactory(object):
    instance = None

    def _init_fields(self):
        self.gameKeyFactory = GameKeyFactory.getInstance()
    

    @staticmethod
    def getInstance():
        return J2MEKeyFactory.instance
    

    def __init__(self):
        J2MEKeyFactory._init_fields(self)
    

    def init(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        gameKeyArray = [self.gameKeyFactory.DOWN, self.gameKeyFactory.FIRE, self.gameKeyFactory.GAME_A, self.gameKeyFactory.GAME_B, self.gameKeyFactory.GAME_C, self.gameKeyFactory.GAME_D, self.gameKeyFactory.KEY_NUM0, self.gameKeyFactory.KEY_NUM1, self.gameKeyFactory.KEY_NUM2, self.gameKeyFactory.KEY_NUM3, self.gameKeyFactory.KEY_NUM4, self.gameKeyFactory.KEY_NUM5, self.gameKeyFactory.KEY_NUM6, self.gameKeyFactory.KEY_NUM7, self.gameKeyFactory.KEY_NUM8, self.gameKeyFactory.KEY_NUM9, self.gameKeyFactory.KEY_POUND, self.gameKeyFactory.KEY_STAR, self.gameKeyFactory.LEFT, self.gameKeyFactory.LEVEL_DOWN, self.gameKeyFactory.LEVEL_UP, self.gameKeyFactory.NONE, self.gameKeyFactory.RIGHT, self.gameKeyFactory.UP]
        inputFactory = InputFactory.getInstance()
        index = len(gameKeyArray)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            inputFactory.add(gameKeyArray[index].getId(), gameKeyArray[index])
    

    @java_hints(input="Input")
    def isSubmission(self, input):
        if input is self.gameKeyFactory.FIRE:
            return True
        return False
    

    @java_hints(input="Input")
    def isDelete(self, input):
        if input is self.gameKeyFactory.GAME_D:
            return True
        return False
    

    @java_hints(input="Input")
    def isBackSpace(self, input):
        return False
    

    @java_hints(input="Input")
    def isUp(self, input):
        if input is self.gameKeyFactory.UP:
            return True
        return False
    

    @java_hints(input="Input")
    def isDown(self, input):
        if input is self.gameKeyFactory.DOWN:
            return True
        return False
    

    @java_hints(input="Input")
    def isLeft(self, input):
        if input is self.gameKeyFactory.LEFT:
            return True
        return False
    

    @java_hints(input="Input")
    def isRight(self, input):
        if input is self.gameKeyFactory.RIGHT:
            return True
        return False
    

    @java_hints(input="Input")
    def isEnter(self, input):
        if input is self.gameKeyFactory.FIRE:
            return True
        return False
from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory


def _J2MEKeyFactory_instance():
    return J2MEKeyFactory()

lazy_static(J2MEKeyFactory, "instance", _J2MEKeyFactory_instance)

