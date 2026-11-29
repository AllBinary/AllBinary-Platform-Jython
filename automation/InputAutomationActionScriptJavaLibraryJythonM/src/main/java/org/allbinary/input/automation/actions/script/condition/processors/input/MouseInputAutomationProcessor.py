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
import threading


class MouseInputAutomationProcessor(object):
    

    def __init__(self):
        pass
    

    # throws Exception
    @staticmethod
    def process(mouseActionScriptInputInterface):
        from ab.org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        logUtil = LogUtil.getInstance()
        commonStrings = CommonStrings.getInstance()
        logUtil.putF(unicode(StringMaker().append("Start - Processing Mouse Input at: ").append(unicode(mouseActionScriptInputInterface.getPoint())).append(" clicks: ").appendint(int(mouseActionScriptInputInterface.getButtonClicks()))), "MouseInputAutomationProcessor", commonStrings.PROCESS)
        inputRobotInterface = mouseActionScriptInputInterface.getInputRobotInterface()
        if mouseActionScriptInputInterface.getPoint().x != -1 and mouseActionScriptInputInterface.getPoint().y != -1:
            inputRobotInterface.mouseMove(mouseActionScriptInputInterface.getPoint())
        time.sleep((mouseActionScriptInputInterface.getTime()) / 1000)
        if mouseActionScriptInputInterface.getButtonClicks() != 0:
            inputRobotInterface.mousePress(mouseActionScriptInputInterface.getButtonClicks())
            time.sleep((mouseActionScriptInputInterface.getTime()) / 1000)
            inputRobotInterface.mouseRelease(mouseActionScriptInputInterface.getButtonClicks())
        time.sleep((mouseActionScriptInputInterface.getTime()) / 1000)
# from org.allbinary.input.automation.robot.InputRobotInterface import InputRobotInterface
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


