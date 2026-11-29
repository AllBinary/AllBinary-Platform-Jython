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
        while True:
            index = index - 1
            if not (index >= 0): break
            inputFactory.add(gameKeyArray[index].getId(), gameKeyArray[index])
    

    def isSubmission(self, input):
        if input == self.gameKeyFactory.FIRE:
            return True
        return False
    

    def isDelete(self, input):
        if input == self.gameKeyFactory.GAME_D:
            return True
        return False
    

    def isBackSpace(self, input):
        return False
    

    def isUp(self, input):
        if input == self.gameKeyFactory.UP:
            return True
        return False
    

    def isDown(self, input):
        if input == self.gameKeyFactory.DOWN:
            return True
        return False
    

    def isLeft(self, input):
        if input == self.gameKeyFactory.LEFT:
            return True
        return False
    

    def isRight(self, input):
        if input == self.gameKeyFactory.RIGHT:
            return True
        return False
    

    def isEnter(self, input):
        if input == self.gameKeyFactory.FIRE:
            return True
        return False
from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory


def _J2MEKeyFactory_instance():
    return J2MEKeyFactory()

lazy_static(J2MEKeyFactory, "instance", _J2MEKeyFactory_instance)

