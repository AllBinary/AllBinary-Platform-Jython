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
# package org.allbinary.game.paint.help

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.game.paint.help.HelpPaintable import HelpPaintable


@java_inherited_overloads
class BasicInputMappingHelpPaintable(HelpPaintable):
    def _java_defaults(self):
        vars(self).setdefault("gameInputMappingArray", None)
        vars(self).setdefault("NONE", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        if "gameInputMappingArray" not in vars(self): self.gameInputMappingArray = None
        self.NONE = GameKeyFactory.getInstance().NONE
    

    def __init__(self, gameInputMappingArray, basicColor):
        BasicInputMappingHelpPaintable._java_defaults(self)
        from ab.org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        super(BasicInputMappingHelpPaintable, self).__init__("Help Screen", BasicColorFactory.getInstance().BLACK, basicColor)
        BasicInputMappingHelpPaintable._init_fields(self)
        self.gameInputMappingArray = gameInputMappingArray
        self.update(self.NONE, self.NONE)
    

    def update(self, selectedGameKey, selectedInput):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
        from ab.org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        gameKeyMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance()
        EQUAL = " = "
        stringMaker = StringMaker()
        size = len(self.gameInputMappingArray)
        keyInfo = [None] * (size)
        gameInputMapping = None
        gameKey = None
        list_ = None
        for index in range(0, size):
            gameInputMapping = self.gameInputMappingArray[index]
            gameKey = gameInputMapping.getGameKey()
            list_ = gameKeyMapping.getInputMapping().getMappedInput(gameKey)
            stringMaker.delete(0, stringMaker.length())
            keyInfo[index] = unicode(stringMaker.append(gameInputMapping.getName()).append(EQUAL).append(self.get(list_)))
        java_super_call(super(BasicInputMappingHelpPaintable, self), "setInputInfoP", keyInfo)
    

    def get(self, keyList):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        commonSeps = CommonSeps.getInstance()
        stringBuffer = StringMaker()
        AND = "and "
        key = None
        size = keyList.size()
        for index in range(0, size):
            key = keyList.objectArray[index]
            stringBuffer.append(key.getName())
            if index + 1 < keyList.size():
                if keyList.size() == 2:
                    stringBuffer.append(commonSeps.SPACE).append(AND)
                else:
                    if index + 2 == keyList.size():
                        stringBuffer.append(commonSeps.COMMA_SEP)
                        stringBuffer.append(AND)
                    else:
                        stringBuffer.append(commonSeps.COMMA_SEP)
        return unicode(stringBuffer)
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
# from org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList


