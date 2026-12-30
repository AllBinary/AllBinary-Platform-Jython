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


class PlatformFormInputMappingFactory(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.inputToGameKeyMapping = InputToGameKeyMapping.getNullInstance()

    def __init__(self):
        PlatformFormInputMappingFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if PlatformFormInputMappingFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            PlatformFormInputMappingFactory.instance = PlatformFormInputMappingFactory()
        return PlatformFormInputMappingFactory.instance
    

    def getOrCreate(self):
        from ab.org.allbinary.game.input.PCKeyFactory import PCKeyFactory
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        from ab.org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            if self.inputToGameKeyMapping is InputToGameKeyMapping.getNullInstance():
                pcKeyFactory = PCKeyFactory.getInstance()
                inputToGameKeyMapping = InputToGameKeyMapping()
                gameKeyFactory = GameKeyFactory.getInstance()
                basicTouchInputFactory = BasicTouchInputFactory.getInstance()
                inputToGameKeyMapping.add(gameKeyFactory.UP, pcKeyFactory.DPAD_UP)
                inputToGameKeyMapping.add(gameKeyFactory.DOWN, pcKeyFactory.DPAD_DOWN)
                inputToGameKeyMapping.add(gameKeyFactory.LEFT, pcKeyFactory.DPAD_LEFT)
                inputToGameKeyMapping.add(gameKeyFactory.RIGHT, pcKeyFactory.DPAD_RIGHT)
                inputToGameKeyMapping.add(gameKeyFactory.KEY_NUM1, pcKeyFactory.ENTER)
                inputToGameKeyMapping.add(gameKeyFactory.UP, basicTouchInputFactory.UP)
                inputToGameKeyMapping.add(gameKeyFactory.LEFT, basicTouchInputFactory.LEFT)
                inputToGameKeyMapping.add(gameKeyFactory.RIGHT, basicTouchInputFactory.RIGHT)
                inputToGameKeyMapping.add(gameKeyFactory.DOWN, basicTouchInputFactory.DOWN)
                self.inputToGameKeyMapping = inputToGameKeyMapping
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.GET_INSTANCE, e)
        return self.inputToGameKeyMapping
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.input.motion.button.BasicTouchInputFactory import BasicTouchInputFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _PlatformFormInputMappingFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(PlatformFormInputMappingFactory, "instance", _PlatformFormInputMappingFactory_instance)

