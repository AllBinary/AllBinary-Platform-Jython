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
# package org.allbinary.input.motion.button

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class CancelTouchButtonInputFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        self.cancelInputArray = [None] * (InputFactory.getInstance().MAX)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if CancelTouchButtonInputFactory.instance == NullUtil.getInstance().NULL_OBJECT:
            CancelTouchButtonInputFactory.instance = CancelTouchButtonInputFactory()
        return CancelTouchButtonInputFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        CancelTouchButtonInputFactory._init_fields(self)
        basicTouchInputFactory = BasicTouchInputFactory.getInstance()
        for index in range(len(self.cancelInputArray) - 1, 0 - 1, -1):
            self.cancelInputArray[index] = basicTouchInputFactory.NONE
        self.cancelInputArray[basicTouchInputFactory.UP.getSourceId()] = basicTouchInputFactory.DOWN
        self.cancelInputArray[basicTouchInputFactory.DOWN.getSourceId()] = basicTouchInputFactory.UP
        self.cancelInputArray[basicTouchInputFactory.LEFT.getSourceId()] = basicTouchInputFactory.RIGHT
        self.cancelInputArray[basicTouchInputFactory.RIGHT.getSourceId()] = basicTouchInputFactory.LEFT
    

    def getCancel(self, touchButtonInput):
        return self.cancelInputArray[touchButtonInput.getSourceId()]
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.logic.NullUtil import NullUtil


def _CancelTouchButtonInputFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(CancelTouchButtonInputFactory, "instance", _CancelTouchButtonInputFactory_instance)

