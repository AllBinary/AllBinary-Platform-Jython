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
# package org.allbinary.input.automation.actions.script.condition.processors.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

import time
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
import threading


class KeyboardInputAutomationProcessor(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    @java_hints(keyActionScriptInputInterface="KeyboardActionScriptInputInterface")
    def process(keyActionScriptInputInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        logUtil.putF((_js if [_js for _js in (CommonLabels.getInstance().START,)][0] is not None else "null") + (_js if [_js for _js in (unicode(keyActionScriptInputInterface),)][0] is not None else "null"), "KeyInputAutomationProcessor", commonStrings.PROCESS)
        inputRobotInterface = keyActionScriptInputInterface.getInputRobotInterface()
        integer = keyActionScriptInputInterface.getKeyArray()
        if keyActionScriptInputInterface.getDelayBetweenKeys() == 0:
            for index in range(0, len(keyActionScriptInputInterface.getKeyArray())):
                if java_predicate(keyActionScriptInputInterface, "isPress"):
                    inputRobotInterface.keyPress(integer[index])
            time.sleep((keyActionScriptInputInterface.getTime()) / 1000)
            for index in range((_jw if [_jw for _jw in (len(keyActionScriptInputInterface.getKeyArray()) - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), 0 - 1, -1):
                if java_predicate(keyActionScriptInputInterface, "isRelease"):
                    inputRobotInterface.keyRelease(integer[index])
        else:
            for index in range(0, len(keyActionScriptInputInterface.getKeyArray())):
                if java_predicate(keyActionScriptInputInterface, "isPress"):
                    inputRobotInterface.keyPress(integer[index])
                time.sleep((keyActionScriptInputInterface.getTime()) / 1000)
                if java_predicate(keyActionScriptInputInterface, "isRelease"):
                    inputRobotInterface.keyRelease(integer[index])
                timeHelper = TimeDelayHelper(keyActionScriptInputInterface.getDelayBetweenKeys())
                toLong = 0
                while not (java_predicate(timeHelper, "isTimeTNT")) or toLong > 6000:
                    toLong = toLong + 1 if toLong != 2147483647 else -2147483648
                    time.sleep((50) / 1000)
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


