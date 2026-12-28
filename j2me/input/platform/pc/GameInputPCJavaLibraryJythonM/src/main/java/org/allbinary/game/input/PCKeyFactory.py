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


class PCKeyFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.math.PositionStrings import PositionStrings
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        self.keyEventWrapper = ABKeyEventWrapper.getInstance()
        self.UNKNOWN = PCGameKey(self.keyEventWrapper.VK_UNDEFINED, "UNKNOWN")
        self.ENTER = PCGameKey(self.keyEventWrapper.VK_ENTER, "Enter")
        self._A = PCGameKey(self.keyEventWrapper.VK_A, "A")
        self._B = PCGameKey(self.keyEventWrapper.VK_B, "B")
        self._C = PCGameKey(self.keyEventWrapper.VK_C, "C")
        self._D = PCGameKey(self.keyEventWrapper.VK_D, "D")
        self._E = PCGameKey(self.keyEventWrapper.VK_E, "E")
        self._F = PCGameKey(self.keyEventWrapper.VK_F, "F")
        self._G = PCGameKey(self.keyEventWrapper.VK_G, "G")
        self._H = PCGameKey(self.keyEventWrapper.VK_H, "H")
        self._I = PCGameKey(self.keyEventWrapper.VK_I, "I")
        self._J = PCGameKey(self.keyEventWrapper.VK_J, "J")
        self._K = PCGameKey(self.keyEventWrapper.VK_K, "K")
        self._L = PCGameKey(self.keyEventWrapper.VK_L, "L")
        self._M = PCGameKey(self.keyEventWrapper.VK_M, "M")
        self._N = PCGameKey(self.keyEventWrapper.VK_N, "N")
        self._O = PCGameKey(self.keyEventWrapper.VK_O, "O")
        self._P = PCGameKey(self.keyEventWrapper.VK_P, "P")
        self._Q = PCGameKey(self.keyEventWrapper.VK_Q, "Q")
        self._R = PCGameKey(self.keyEventWrapper.VK_R, "R")
        self._S = PCGameKey(self.keyEventWrapper.VK_S, "S")
        self._T = PCGameKey(self.keyEventWrapper.VK_T, "T")
        self._U = PCGameKey(self.keyEventWrapper.VK_U, "U")
        self._V = PCGameKey(self.keyEventWrapper.VK_V, "V")
        self._W = PCGameKey(self.keyEventWrapper.VK_W, "W")
        self._X = PCGameKey(self.keyEventWrapper.VK_X, "X")
        self._Y = PCGameKey(self.keyEventWrapper.VK_Y, "Y")
        self._Z = PCGameKey(self.keyEventWrapper.VK_Z, "Z")
        self.a = PCGameKey(97, "a")
        self.b = PCGameKey(98, "b")
        self.c = PCGameKey(99, "c")
        self.d = PCGameKey(100, "d")
        self.e = PCGameKey(101, "e")
        self.f = PCGameKey(102, "f")
        self.g = PCGameKey(103, "g")
        self.h = PCGameKey(104, "h")
        self.i = PCGameKey(105, "i")
        self.j = PCGameKey(106, "j")
        self.k = PCGameKey(107, "k")
        self.l = PCGameKey(108, "l")
        self.m = PCGameKey(109, "m")
        self.n = PCGameKey(110, "n")
        self.o = PCGameKey(111, "o")
        self.p = PCGameKey(112, "p")
        self.q = PCGameKey(113, "q")
        self.r = PCGameKey(114, "r")
        self.s = PCGameKey(115, "s")
        self.t = PCGameKey(116, "t")
        self.u = PCGameKey(117, "u")
        self.v = PCGameKey(118, "v")
        self.w = PCGameKey(119, "w")
        self.x = PCGameKey(120, PositionStrings.getInstance().X)
        self.y = PCGameKey(121, PositionStrings.getInstance().Y)
        self.z = PCGameKey(122, "z")
        self.ZERO = PCGameKey(self.keyEventWrapper.VK_0, CommonPhoneStrings.getInstance().ZERO)
        self.ONE = PCGameKey(self.keyEventWrapper.VK_1, CommonPhoneStrings.getInstance().ONE)
        self.TWO = PCGameKey(self.keyEventWrapper.VK_2, CommonPhoneStrings.getInstance().TWO)
        self.THREE = PCGameKey(self.keyEventWrapper.VK_3, CommonPhoneStrings.getInstance().THREE)
        self.FOUR = PCGameKey(self.keyEventWrapper.VK_4, CommonPhoneStrings.getInstance().FOUR)
        self.FIVE = PCGameKey(self.keyEventWrapper.VK_5, CommonPhoneStrings.getInstance().FIVE)
        self.SIX = PCGameKey(self.keyEventWrapper.VK_6, CommonPhoneStrings.getInstance().SIX)
        self.SEVEN = PCGameKey(self.keyEventWrapper.VK_7, CommonPhoneStrings.getInstance().SEVEN)
        self.EIGHT = PCGameKey(self.keyEventWrapper.VK_8, CommonPhoneStrings.getInstance().EIGHT)
        self.NINE = PCGameKey(self.keyEventWrapper.VK_9, CommonPhoneStrings.getInstance().NINE)
        self.DPAD_UP = PCGameKey(self.keyEventWrapper.VK_UP, CommonPhoneStrings.getInstance().UP)
        self.DPAD_DOWN = PCGameKey(self.keyEventWrapper.VK_DOWN, CommonPhoneStrings.getInstance().DOWN)
        self.DPAD_LEFT = PCGameKey(self.keyEventWrapper.VK_LEFT, CommonPhoneStrings.getInstance().LEFT)
        self.DPAD_RIGHT = PCGameKey(self.keyEventWrapper.VK_RIGHT, CommonPhoneStrings.getInstance().RIGHT)
        self.DPAD_UP2 = self.DPAD_UP
        self.DPAD_DOWN2 = self.DPAD_DOWN
        self.DPAD_LEFT2 = self.DPAD_LEFT
        self.DPAD_RIGHT2 = self.DPAD_RIGHT
        self.COMMA = PCGameKey(self.keyEventWrapper.VK_COMMA, "COMMA")
        self.SPACE = PCGameKey(self.keyEventWrapper.VK_SPACE, "SPACE")
        self.DEL = PCGameKey(self.keyEventWrapper.VK_DELETE, "DEL")
        self.STAR = PCGameKey(42, CommonPhoneStrings.getInstance().STAR)
        self.QUESTION = PCGameKey(47, "?")
        self.PERIOD = PCGameKey(self.keyEventWrapper.VK_PERIOD, CommonSeps.getInstance().PERIOD)
        self.ESCAPE = PCGameKey(self.keyEventWrapper.VK_ESCAPE, "Esc")
        self.BACK_SPACE = PCGameKey(self.keyEventWrapper.VK_BACK_SPACE, "Backspace")

    def __init__(self):
        PCKeyFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PCKeyFactory.SINGLETON
    

    @java_hints(input="Input")
    def isSubmission(self, input):
        if input is self.ENTER:
            return True
        return False
    

    @java_hints(input="Input")
    def isDelete(self, input):
        if input is self.DEL:
            return True
        return False
    

    @java_hints(input="Input")
    def isBackSpace(self, input):
        if input is self.BACK_SPACE:
            return True
        return False
    

    @java_hints(input="Input")
    def isUp(self, input):
        if input is self.DPAD_UP or input is self.DPAD_UP2:
            return True
        return False
    

    @java_hints(input="Input")
    def isDown(self, input):
        if input is self.DPAD_DOWN or input is self.DPAD_DOWN2:
            return True
        return False
    

    @java_hints(input="Input")
    def isLeft(self, input):
        if input is self.DPAD_LEFT or input is self.DPAD_LEFT2:
            return True
        return False
    

    @java_hints(input="Input")
    def isRight(self, input):
        if input is self.DPAD_RIGHT or input is self.DPAD_RIGHT2:
            return True
        return False
    

    @java_hints(input="Input")
    def isEnter(self, input):
        if input is self.ENTER:
            return True
        return False
# from org.allbinary.math.PositionStrings import PositionStrings
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
from ab.org.allbinary.game.input.ABKeyEventWrapper import ABKeyEventWrapper
from ab.org.allbinary.game.input.PCGameKey import PCGameKey


def _PCKeyFactory_SINGLETON():
    return PCKeyFactory()

lazy_static(PCKeyFactory, "SINGLETON", _PCKeyFactory_SINGLETON)

