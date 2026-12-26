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
# package org.allbinary.game.input.mapping

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.input.mapping.InputMapping import InputMapping


@java_inherited_overloads
class InputToGameKeyMapping(InputMapping):
    instance = None
    def _java_defaults(self):
        vars(self).setdefault("gameKeyFactory", None)
        vars(self).setdefault("mappedGameKeys", None)
        vars(self).setdefault("platformToGameKeyMapping", None)
        vars(self).setdefault("negativePlatformToGameKeyMapping", None)

    def _init_fields(self):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.GameKeyFactory import GameKeyFactory
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        self.gameKeyFactory = GameKeyFactory.getInstance()
        self.mappedGameKeys = [self.gameKeyFactory.UP, self.gameKeyFactory.DOWN, self.gameKeyFactory.LEFT, self.gameKeyFactory.RIGHT]
        self.platformToGameKeyMapping = [None] * (InputFactory.getInstance().MAX)
        self.negativePlatformToGameKeyMapping = [None] * (0)
    

    @staticmethod
    def getNullInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if InputToGameKeyMapping.instance is NullUtil.getInstance().NULL_OBJECT:
            InputToGameKeyMapping.instance = InputToGameKeyMapping()
        return InputToGameKeyMapping.instance
    

    def __init__(self):
        InputToGameKeyMapping._java_defaults(self)
        super(InputToGameKeyMapping, self).__init__()
        InputToGameKeyMapping._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.clear()
    

    def clear(self):
        for index in range((_jw if [_jw for _jw in (len(self.platformToGameKeyMapping) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            self.platformToGameKeyMapping[index] = self.gameKeyFactory.NONE
    

    def removeAll(self):
        java_super_call(super(InputToGameKeyMapping, self), "removeAll")
        self.clear()
    

    @java_hints(inputToGameKeyMapping="InputToGameKeyMapping")
    def addMapping(self, inputToGameKeyMapping):
        from ab.org.allbinary.game.input.Input import Input
        for index in range((_jw if [_jw for _jw in (inputToGameKeyMapping.getMaxMappable() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            input = inputToGameKeyMapping.getInstance(index)
            if input is not self.gameKeyFactory.NONE:
                self.addAll(input, inputToGameKeyMapping.getMappedInput(input))
    

    @java_hints(input="Input", list_="BasicArrayList")
    def addAll(self, input, list_):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            mappedToInput = list_.objectArray[index]
            self.add(input, mappedToInput)
    

    @java_hints(input="Input", mappedToInput="Input")
    def add(self, input, mappedToInput):
        from ab.org.allbinary.game.input.Input import Input
        java_super_call(super(InputToGameKeyMapping, self), "add", input, mappedToInput)
        self.set(input, mappedToInput)
    

    @java_hints(input="Input", mappedToInput="Input")
    def remove(self, input, mappedToInput):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(StringUtil.getInstance().toString(input)).append(" == ").append(StringUtil.getInstance().toString(mappedToInput))), self, "InputToGameKeyMapping::remove")
        java_super_call(super(InputToGameKeyMapping, self), "remove", input, mappedToInput)
        self.set(input, self.gameKeyFactory.NONE)
    

    @java_hints(input="Input", mappedToInput="Input")
    def set(self, input, mappedToInput):
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.game.input.Input import Input
        id = mappedToInput.getId()
        if id >= 0 and id < len(self.platformToGameKeyMapping):
            self.platformToGameKeyMapping[id] = input
    

    def getMaxMappable(self):
        return len(self.platformToGameKeyMapping)
    

    @java_hints(id="int")
    def getReverseInstance(self, id):
        from ab.org.allbinary.game.input.Input import Input
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = BasicArrayListD()
        inputFactory = InputFactory.getInstance()
        for index in range(0, len(self.platformToGameKeyMapping)):
            if self.platformToGameKeyMapping[index].getId() == id:
                input = inputFactory.getInstanceById(index)
                if input is not None:
                    list_.add(input)
        return list_
    

    # throws Exception
    @java_hints(canvas="Canvas", gameKey="GameKey")
    def initGameKey(self, canvas, gameKey):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.GameKey import GameKey
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        key = canvas.getKeyCode(gameKey.getId())
        if key < 0 and (_jw if [_jw for _jw in (-key,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < len(self.negativePlatformToGameKeyMapping):
            self.negativePlatformToGameKeyMapping[(_jw if [_jw for _jw in (-key,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)] = gameKey
        elif key > 0:
            if self.platformToGameKeyMapping[key] is self.gameKeyFactory.NONE:
                self.platformToGameKeyMapping[key] = gameKey
        else:
            PreLogUtil.putOE(unicode(StringMaker().append(unicode(gameKey)).append(CommonSeps.getInstance().COLON_SEP).appendint(key)), self, self.commonStrings.INIT, Exception())
    

    # throws Exception
    @java_hints(canvas="Canvas")
    def getSmallestCanvasGameKeyCode(self, canvas):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        nextKey = 0
        smallestKey = 0
        index = len(self.mappedGameKeys)
        while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
            nextKey = canvas.getKeyCode(self.mappedGameKeys[index].getId())
            if nextKey < smallestKey:
                smallestKey = nextKey
        return smallestKey
    

    @java_hints(canvas="Canvas")
    def init(self, canvas):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.GameKey import GameKey
        try:
            negativePlatformToGameKeyMapping = [None] * (0)
            smallestKey = self.getSmallestCanvasGameKeyCode(canvas)
            if smallestKey < 0:
                smallestKey = smallestKey - 1 if smallestKey != -2147483648 else 2147483647
                if smallestKey < -256:
                    smallestKey = -256
                negativePlatformToGameKeyMapping = [None] * (((((-smallestKey) + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                index = len(negativePlatformToGameKeyMapping)
                while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                    negativePlatformToGameKeyMapping[index] = self.gameKeyFactory.NONE
                self.negativePlatformToGameKeyMapping = negativePlatformToGameKeyMapping
            index = len(self.mappedGameKeys)
            while [index for index in (index - 1 if index > -1073741823 else (index - 1 if index != -2147483648 else 2147483647),)][0] >= 0:
                self.initGameKey(canvas, self.mappedGameKeys[index])
        except BaseException as t:
            self.logUtil.put(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, t)
    

    @java_hints(canvas="Canvas", id="int")
    def getInstanceForCanvas(self, canvas, id):
        from ab.javax.microedition.lcdui.Canvas import Canvas
        from ab.org.allbinary.game.input.GameKey import GameKey
        if id >= 0 and id < len(self.platformToGameKeyMapping):
            return self.platformToGameKeyMapping[id]
        elif id < 0 and (_jw if [_jw for _jw in (-id,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < len(self.negativePlatformToGameKeyMapping):
            return self.negativePlatformToGameKeyMapping[(_jw if [_jw for _jw in (-id,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)]
        else:
            return self.gameKeyFactory.NONE
    

    @java_hints(id="int")
    def getInstance(self, id):
        from ab.org.allbinary.game.input.GameKey import GameKey
        if id >= 0 and id < len(self.platformToGameKeyMapping):
            return self.platformToGameKeyMapping[id]
        elif id < 0 and (_jw if [_jw for _jw in (-id,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) < len(self.negativePlatformToGameKeyMapping):
            return self.negativePlatformToGameKeyMapping[(_jw if [_jw for _jw in (-id,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)]
        else:
            return self.gameKeyFactory.NONE
# from javax.microedition.lcdui.Canvas import Canvas
# from org.allbinary.game.input.GameKey import GameKey
# from org.allbinary.game.input.GameKeyFactory import GameKeyFactory
# from org.allbinary.game.input.Input import Input
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _InputToGameKeyMapping_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(InputToGameKeyMapping, "instance", _InputToGameKeyMapping_instance)

