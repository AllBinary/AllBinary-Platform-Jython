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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.org.allbinary.game.paint.help.HelpPaintable import HelpPaintable


@java_inherited_overloads
class InputMappingHelpPaintable(HelpPaintable):
    AND = " and "
    SEP = ", "
    MORE_THAN_TWO_IN_LIST_AND = ", and "
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("stringUtil", None)
        vars(self).setdefault("basicColorFactory", None)
        vars(self).setdefault("NONE", None)
        vars(self).setdefault("EMPTY_STRING", None)
        vars(self).setdefault("gameInputMappingArray", None)
        vars(self).setdefault("keyMappingArray", None)
        vars(self).setdefault("actionBasicColor", None)
        vars(self).setdefault("inputBasicColorArray", None)
        vars(self).setdefault("selectedBasicColor", None)
        vars(self).setdefault("updateMyFontProperties", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.stringUtil = StringUtil.getInstance()
        self.basicColorFactory = BasicColorFactory.getInstance()
        self.NONE = GameKeyFactory.getInstance().NONE
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        if "gameInputMappingArray" not in vars(self): self.gameInputMappingArray = None
        self.keyMappingArray = [None] * (0)
        self.actionBasicColor = BasicColorUtil.getInstance().ZERO_ARRAY
        self.inputBasicColorArray = [[None] * (0) for _ in range(0)]
        if "selectedBasicColor" not in vars(self): self.selectedBasicColor = None
        self.updateMyFontProperties = UpdateMyFontProperties()
    

    @java_hints(gameInputMappingArray="list[GameInputMapping]", backgroundBasicColor="BasicColor", basicColor="BasicColor")
    def __init__(self, gameInputMappingArray, backgroundBasicColor, basicColor):
        InputMappingHelpPaintable._java_defaults(self)
        from ab.org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(InputMappingHelpPaintable, self).__init__("Input Mapping", backgroundBasicColor, basicColor)
        InputMappingHelpPaintable._init_fields(self)
        self.gameInputMappingArray = gameInputMappingArray
        self.update(self.NONE, self.NONE)
        if backgroundBasicColor is self.basicColorFactory.WHITE or basicColor is self.basicColorFactory.WHITE:
            self.selectedBasicColor = self.basicColorFactory.RED
        else:
            self.selectedBasicColor = self.basicColorFactory.WHITE
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.org.allbinary.game.paint.help.UpdateMyFontProperties import UpdateMyFontProperties
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        font = graphics.getFont()
        updateMyFontProperties = UpdateMyFontProperties()
        updateMyFontProperties.charHeight = font.getHeight()
        stringMaker = StringMaker()
        inputInfo = self.inputInfo
        size = len(inputInfo)
        updateMyFontProperties.actionStringArray = [None] * (size)
        updateMyFontProperties.keymappingBeginWidthArray = [0] * (size)
        updateMyFontProperties.actionStringDeltaXArray = [0] * (size)
        updateMyFontProperties.inputDeltaXArray = [[0] * (0) for _ in range(size)]
        updateMyFontProperties.sepArray = [[None] * (0) for _ in range(size)]
        updateMyFontProperties.sepWidthArray = [[0] * (0) for _ in range(size)]
        list_ = None
        keyMappings = None
        actionString = None
        input = None
        size2 = 0
        for index in range(0, size):
            list_ = self.keyMappingArray[index]
            keyMappings = self.get(list_)
            stringMaker.delete(0, stringMaker.length())
            actionString = unicode(stringMaker.append(inputInfo[index]).append(self.commonSeps.COLON).append(self.commonSeps.SPACE).append(self.commonSeps.SPACE))
            updateMyFontProperties.actionStringArray[index] = actionString
            stringMaker.delete(0, stringMaker.length())
            updateMyFontProperties.keymappingBeginWidthArray.__setitem__(index, (font.stringWidth(unicode(stringMaker.append(updateMyFontProperties.actionStringArray[index]).append(keyMappings))) >> 1))
            updateMyFontProperties.actionStringDeltaXArray.__setitem__(index, font.stringWidth(actionString))
            size2 = list_.size()
            updateMyFontProperties.inputDeltaXArray[index] = [0] * (size2)
            updateMyFontProperties.sepArray[index] = [None] * (size2)
            updateMyFontProperties.sepWidthArray[index] = [0] * (size2)
            for index2 in range(0, size2):
                input = list_.objectArray[index2]
                updateMyFontProperties.inputDeltaXArray[index].__setitem__(index2, font.stringWidth(input.getName()))
                updateMyFontProperties.sepArray[index][index2] = self.EMPTY_STRING
                if (_jw if [_jw for _jw in (index2 + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < list_.size():
                    if list_.size() == 2:
                        updateMyFontProperties.sepArray[index][index2] = InputMappingHelpPaintable.AND
                    else:
                        if (_jw if [_jw for _jw in (index2 + 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == list_.size():
                            updateMyFontProperties.sepArray[index][index2] = InputMappingHelpPaintable.MORE_THAN_TWO_IN_LIST_AND
                        else:
                            updateMyFontProperties.sepArray[index][index2] = InputMappingHelpPaintable.SEP
                if updateMyFontProperties.sepArray[index][index2] != self.EMPTY_STRING:
                    updateMyFontProperties.sepWidthArray[index].__setitem__(index2, font.stringWidth(updateMyFontProperties.sepArray[index][index2]))
        self.updateMyFontProperties = updateMyFontProperties
        java_super_call(super(InputMappingHelpPaintable, self), "updateMeasurement", graphics)
    

    @java_hints(selectedGameKey="GameKey", selectedInput="Input")
    def update(self, selectedGameKey, selectedInput):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
        from ab.org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
        from ab.org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringMaker = StringMaker()
        self.logUtil.putF(unicode(stringMaker.append(CommonLabels.getInstance().START_LABEL).append("selected GameKey: ").append(self.stringUtil.toString(selectedGameKey)).append(" Input: ").append(self.stringUtil.toString(selectedInput))), self, self.commonStrings.UPDATE)
        gameKeyMapping = PlatformInputMappingFactory.getInstance().getPersistentInputMappingInstance()
        size = len(self.gameInputMappingArray)
        keyInfo = [None] * (size)
        keyMappingArray = [None] * (size)
        actionBasicColor = [None] * (size)
        inputBasicColorArray = [None] * (size)
        gameInputMapping = None
        gameKey = None
        list_ = None
        for index in range(0, size):
            gameInputMapping = self.gameInputMappingArray[index]
            gameKey = gameInputMapping.getGameKey()
            list_ = gameKeyMapping.getInputMapping().getMappedInput(gameKey)
            size2 = list_.size()
            inputBasicColorArray[index] = [None] * (size2)
            for index2 in range(0, size2):
                inputBasicColorArray[index][index2] = self.basicColor
            if gameKey is selectedGameKey:
                stringMaker.delete(0, stringMaker.length())
                self.logUtil.putF(unicode(stringMaker.append("Found: selected GameKey: ").append(self.stringUtil.toString(selectedGameKey))), self, self.commonStrings.UPDATE)
                actionBasicColor[index] = self.selectedBasicColor
                indexOfSelectedInput = list_.indexOf(selectedInput)
                if indexOfSelectedInput >= 0:
                    stringMaker.delete(0, stringMaker.length())
                    self.logUtil.putF(unicode(stringMaker.append("Found: selected Input: ").append(self.stringUtil.toString(selectedInput))), self, self.commonStrings.UPDATE)
                    inputBasicColorArray[index][indexOfSelectedInput] = self.selectedBasicColor
            else:
                actionBasicColor[index] = self.basicColor
            keyInfo[index] = gameInputMapping.getName()
            keyMappingArray[index] = list_
        self.keyMappingArray = keyMappingArray
        self.actionBasicColor = actionBasicColor
        self.inputBasicColorArray = inputBasicColorArray
        java_super_call(super(InputMappingHelpPaintable, self), "setInputInfoP", keyInfo)
        self.myFontProcessor = self.updateMyFontProcessor
    

    @java_hints(keyList="BasicArrayList")
    def get(self, keyList):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringBuffer = StringMaker()
        key = None
        size = keyList.size()
        for index in range(0, size):
            key = keyList.objectArray[index]
            stringBuffer.append(key.getName())
            if (_jw if [_jw for _jw in (index + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < keyList.size():
                if keyList.size() == 2:
                    stringBuffer.append(InputMappingHelpPaintable.AND)
                else:
                    if (_jw if [_jw for _jw in (index + 2,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) == keyList.size():
                        stringBuffer.append(InputMappingHelpPaintable.MORE_THAN_TWO_IN_LIST_AND)
                    else:
                        stringBuffer.append(InputMappingHelpPaintable.SEP)
        return unicode(stringBuffer)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.myFontProcessor.process(graphics)
        halfWidth = self.displayInfo.getLastHalfWidth()
        graphics.setColor(int(self.basicColor))
        graphics.drawString(self.title, (_jw if [_jw for _jw in (halfWidth - self.titleBeginWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.updateMyFontProperties.charHeight, self.anchor)
        inputInfo = self.inputInfo
        size = len(inputInfo)
        y = 0
        deltaX = 0
        size2 = 0
        actionString = None
        input = None
        list_ = None
        sep = None
        beginWidth = 0
        for index in range(0, size):
            y = (_jw if [_jw for _jw in ((index + 3) * self.updateMyFontProperties.charHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            deltaX = 0
            list_ = self.keyMappingArray[index]
            size2 = list_.size()
            beginWidth = self.updateMyFontProperties.keymappingBeginWidthArray[index]
            graphics.setColor(int(self.actionBasicColor[index]))
            actionString = self.updateMyFontProperties.actionStringArray[index]
            graphics.drawString(actionString, (_jw if [_jw for _jw in (halfWidth - beginWidth + deltaX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, self.anchor)
            deltaX = (_jw if [_jw for _jw in (deltaX + self.updateMyFontProperties.actionStringDeltaXArray[index],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            for index2 in range(0, size2):
                input = list_.objectArray[index2]
                graphics.setColor(int(self.inputBasicColorArray[index][index2]))
                graphics.drawString(input.getName(), (_jw if [_jw for _jw in (halfWidth - beginWidth + deltaX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, self.anchor)
                deltaX = (_jw if [_jw for _jw in (deltaX + self.updateMyFontProperties.inputDeltaXArray[index][index2],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                sep = self.updateMyFontProperties.sepArray[index][index2]
                graphics.setColor(int(self.basicColor))
                graphics.drawString(sep, (_jw if [_jw for _jw in (halfWidth - beginWidth + deltaX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, self.anchor)
                deltaX = (_jw if [_jw for _jw in (deltaX + self.updateMyFontProperties.sepWidthArray[index][index2],)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.PlatformInputMappingFactory import PlatformInputMappingFactory
# from org.allbinary.game.input.mapping.GameInputMapping import GameInputMapping
# from org.allbinary.game.input.mapping.PersistentInputMapping import PersistentInputMapping
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
from ab.org.allbinary.game.paint.help.UpdateMyFontProperties import UpdateMyFontProperties


