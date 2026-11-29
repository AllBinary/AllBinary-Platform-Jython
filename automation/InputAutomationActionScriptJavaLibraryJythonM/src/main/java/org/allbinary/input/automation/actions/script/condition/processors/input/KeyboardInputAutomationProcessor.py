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

import time
from ab.java.lang.JavaRuntimeStatic import java_predicate
import threading


class KeyboardInputAutomationProcessor(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def process(keyActionScriptInputInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        logUtil.putF(unicode(CommonLabels.getInstance().START) + unicode(keyActionScriptInputInterface), "KeyInputAutomationProcessor", commonStrings.PROCESS)
        inputRobotInterface = keyActionScriptInputInterface.getInputRobotInterface()
        integer = keyActionScriptInputInterface.getKeyArray()
        if keyActionScriptInputInterface.getDelayBetweenKeys() == 0:
            for index in range(0, len(keyActionScriptInputInterface.getKeyArray())):
                if java_predicate(keyActionScriptInputInterface, "isPress"):
                    inputRobotInterface.keyPress(integer[index])
            time.sleep((keyActionScriptInputInterface.getTime()) / 1000)
            for index in range(len(keyActionScriptInputInterface.getKeyArray()) - 1, 0 - 1, -1):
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
                    toLong += 1
                    time.sleep((50) / 1000)
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


