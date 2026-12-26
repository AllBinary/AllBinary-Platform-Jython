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
        self.UNKNOWN = PCGameKey(254, "UNKNOWN")
        self.ENTER = PCGameKey(13, "Enter")
        self._A = PCGameKey(65, "A")
        self._B = PCGameKey(66, "B")
        self._C = PCGameKey(67, "C")
        self._D = PCGameKey(68, "D")
        self._E = PCGameKey(69, "E")
        self._F = PCGameKey(70, "F")
        self._G = PCGameKey(71, "G")
        self._H = PCGameKey(72, "H")
        self._I = PCGameKey(73, "I")
        self._J = PCGameKey(74, "J")
        self._K = PCGameKey(75, "K")
        self._L = PCGameKey(76, "L")
        self._M = PCGameKey(77, "M")
        self._N = PCGameKey(78, "N")
        self._O = PCGameKey(79, "O")
        self._P = PCGameKey(80, "P")
        self._Q = PCGameKey(81, "Q")
        self._R = PCGameKey(82, "R")
        self._S = PCGameKey(83, "S")
        self._T = PCGameKey(84, "T")
        self._U = PCGameKey(85, "U")
        self._V = PCGameKey(86, "V")
        self._W = PCGameKey(87, "W")
        self._X = PCGameKey(88, "X")
        self._Y = PCGameKey(89, "Y")
        self._Z = PCGameKey(90, "Z")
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
        self.ZERO = PCGameKey(48, CommonPhoneStrings.getInstance().ZERO)
        self.ONE = PCGameKey(49, CommonPhoneStrings.getInstance().ONE)
        self.TWO = PCGameKey(50, CommonPhoneStrings.getInstance().TWO)
        self.THREE = PCGameKey(51, CommonPhoneStrings.getInstance().THREE)
        self.FOUR = PCGameKey(52, CommonPhoneStrings.getInstance().FOUR)
        self.FIVE = PCGameKey(53, CommonPhoneStrings.getInstance().FIVE)
        self.SIX = PCGameKey(54, CommonPhoneStrings.getInstance().SIX)
        self.SEVEN = PCGameKey(55, CommonPhoneStrings.getInstance().SEVEN)
        self.EIGHT = PCGameKey(56, CommonPhoneStrings.getInstance().EIGHT)
        self.NINE = PCGameKey(57, CommonPhoneStrings.getInstance().NINE)
        self.DPAD_UP = PCGameKey(38, CommonPhoneStrings.getInstance().UP)
        self.DPAD_DOWN = PCGameKey(40, CommonPhoneStrings.getInstance().DOWN)
        self.DPAD_LEFT = PCGameKey(37, CommonPhoneStrings.getInstance().LEFT)
        self.DPAD_RIGHT = PCGameKey(39, CommonPhoneStrings.getInstance().RIGHT)
        self.DPAD_UP2 = self.DPAD_UP
        self.DPAD_DOWN2 = self.DPAD_DOWN
        self.DPAD_LEFT2 = self.DPAD_LEFT
        self.DPAD_RIGHT2 = self.DPAD_RIGHT
        self.COMMA = PCGameKey(44, "COMMA")
        self.SPACE = PCGameKey(32, "SPACE")
        self.DEL = PCGameKey(46, "DEL")
        self.STAR = PCGameKey(42, CommonPhoneStrings.getInstance().STAR)
        self.QUESTION = PCGameKey(47, "?")
        self.PERIOD = PCGameKey(46, CommonSeps.getInstance().PERIOD)
        self.ESCAPE = PCGameKey(27, "Esc")
        self.BACK_SPACE = PCGameKey(8, "Backspace")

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
from ab.org.allbinary.game.input.PCGameKey import PCGameKey


def _PCKeyFactory_SINGLETON():
    return PCKeyFactory()

lazy_static(PCKeyFactory, "SINGLETON", _PCKeyFactory_SINGLETON)

