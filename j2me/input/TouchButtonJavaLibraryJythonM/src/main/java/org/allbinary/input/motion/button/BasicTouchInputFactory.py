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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaMonitor import java_monitor, java_wait
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading
from ab.java.lang.JavaRuntimeStatic import lazy_static


class BasicTouchInputFactory(object):
    instance = None
    _lock = threading.RLock()

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.thread.SynchObject import SynchObject
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.lockObject = SynchObject()
        self.logUtil = LogUtil.getInstance()
        if "SPECIAL_BUTTON_SEVEN_TESTING_ONLY" not in vars(self): self.SPECIAL_BUTTON_SEVEN_TESTING_ONLY = None
        if "SPECIAL_BUTTON_EIGHT_TESTING_ONLY" not in vars(self): self.SPECIAL_BUTTON_EIGHT_TESTING_ONLY = None
        if "SPECIAL_BUTTON_SIX" not in vars(self): self.SPECIAL_BUTTON_SIX = None
        if "SPECIAL_BUTTON_FIVE" not in vars(self): self.SPECIAL_BUTTON_FIVE = None
        if "SPECIAL_BUTTON_FOUR" not in vars(self): self.SPECIAL_BUTTON_FOUR = None
        if "SPECIAL_BUTTON_THREE" not in vars(self): self.SPECIAL_BUTTON_THREE = None
        if "SPECIAL_BUTTON_TWO" not in vars(self): self.SPECIAL_BUTTON_TWO = None
        if "SPECIAL_BUTTON_ONE" not in vars(self): self.SPECIAL_BUTTON_ONE = None
        if "UP" not in vars(self): self.UP = None
        if "LEFT" not in vars(self): self.LEFT = None
        if "RIGHT" not in vars(self): self.RIGHT = None
        if "DOWN" not in vars(self): self.DOWN = None
        if "NONE" not in vars(self): self.NONE = None
        self.initialized = False
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if BasicTouchInputFactory.instance is NullUtil.getInstance().NULL_OBJECT:
            BasicTouchInputFactory.instance = BasicTouchInputFactory()
        return BasicTouchInputFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.input.motion.button.TouchButtonInput import TouchButtonInput
        from ab.org.allbinary.game.input.InputFactory import InputFactory
        BasicTouchInputFactory._init_fields(self)
        MAX = InputFactory.getInstance().MAX
        self.SPECIAL_BUTTON_SEVEN_TESTING_ONLY = TouchButtonInput((_jw if [_jw for _jw in (MAX - 41,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 7 - Testing Only May Cross Over Key Values")
        self.SPECIAL_BUTTON_EIGHT_TESTING_ONLY = TouchButtonInput((_jw if [_jw for _jw in (MAX - 42,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 8 - Testing Only May Cross Over Key Values")
        self.SPECIAL_BUTTON_SIX = TouchButtonInput((_jw if [_jw for _jw in (MAX - 30,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 6")
        self.SPECIAL_BUTTON_FIVE = TouchButtonInput((_jw if [_jw for _jw in (MAX - 31,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 5")
        self.SPECIAL_BUTTON_FOUR = TouchButtonInput((_jw if [_jw for _jw in (MAX - 32,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 4")
        self.SPECIAL_BUTTON_THREE = TouchButtonInput((_jw if [_jw for _jw in (MAX - 33,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 3")
        self.SPECIAL_BUTTON_TWO = TouchButtonInput((_jw if [_jw for _jw in (MAX - 34,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 2")
        self.SPECIAL_BUTTON_ONE = TouchButtonInput((_jw if [_jw for _jw in (MAX - 35,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Button 1")
        self.UP = TouchButtonInput((_jw if [_jw for _jw in (MAX - 36,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Up Button")
        self.LEFT = TouchButtonInput((_jw if [_jw for _jw in (MAX - 37,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Left Button")
        self.RIGHT = TouchButtonInput((_jw if [_jw for _jw in (MAX - 38,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Right Button")
        self.DOWN = TouchButtonInput((_jw if [_jw for _jw in (MAX - 39,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "Down Button")
        self.NONE = TouchButtonInput((_jw if [_jw for _jw in (MAX - 40,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), "No Button")
    

    @java_hints(inputToGameKeyMapping="InputToGameKeyMapping")
    def init(self, inputToGameKeyMapping):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        with java_monitor(self.lockObject):
            if not (self.initialized):
                self.initialized = True
                self.list_.add(self.UP)
                self.list_.add(self.LEFT)
                self.list_.add(self.RIGHT)
                self.list_.add(self.DOWN)
                self.list_.add(self.SPECIAL_BUTTON_TWO)
                self.list_.add(self.SPECIAL_BUTTON_FOUR)
                self.list_.add(self.SPECIAL_BUTTON_THREE)
                self.list_.add(self.SPECIAL_BUTTON_ONE)
                self.list_.add(self.SPECIAL_BUTTON_FIVE)
                self.list_.add(self.SPECIAL_BUTTON_SIX)
                self.list_.add(self.SPECIAL_BUTTON_SIX)
                self.list_.add(self.SPECIAL_BUTTON_SEVEN_TESTING_ONLY)
                self.list_.add(self.SPECIAL_BUTTON_EIGHT_TESTING_ONLY)
                self.updateAllFromList(self.list_, inputToGameKeyMapping)
    

    @java_hints(inputToGameKeyMapping="InputToGameKeyMapping")
    def updateAll(self, inputToGameKeyMapping):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        self.updateAllFromList(self.list_, inputToGameKeyMapping)
    

    @java_hints(list_="BasicArrayList", inputToGameKeyMapping="InputToGameKeyMapping")
    def updateAllFromList(self, list_, inputToGameKeyMapping):
        from ab.org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).appendint(list_.size())), self, "updateAll")
        touchButtonInput = None
        for index in range((_jw if [_jw for _jw in (list_.size() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
            touchButtonInput = list_.objectArray[index]
            touchButtonInput.update(inputToGameKeyMapping)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.game.input.InputFactory import InputFactory
# from org.allbinary.game.input.mapping.InputToGameKeyMapping import InputToGameKeyMapping
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.thread.SynchObject import SynchObject
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _BasicTouchInputFactory_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(BasicTouchInputFactory, "instance", _BasicTouchInputFactory_instance)

