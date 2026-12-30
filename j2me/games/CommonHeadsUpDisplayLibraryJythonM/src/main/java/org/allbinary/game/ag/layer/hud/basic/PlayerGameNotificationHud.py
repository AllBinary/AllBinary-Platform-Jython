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
# package org.allbinary.game.ag.layer.hud.basic

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotificationHud import GameNotificationHud
from ab.org.allbinary.graphics.font.UpdateMyFontInterface import UpdateMyFontInterface


@java_inherited_overloads
class PlayerGameNotificationHud(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(GameNotificationHud, UpdateMyFontInterface))
    def _java_defaults(self):
        vars(self).setdefault("gameTickTimeDelayHelper", None)
        vars(self).setdefault("EMPTY_STRING", None)
        vars(self).setdefault("displayInfo_pPlayerGameNotificationHud", None)
        vars(self).setdefault("timeDelayHelper", None)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("gameNotification", None)
        vars(self).setdefault("permanentGameNotification", None)
        vars(self).setdefault("setAndRemoveProcessor", None)
        vars(self).setdefault("nextUnremoveableProcessor", None)
        vars(self).setdefault("processor", None)
        vars(self).setdefault("PERMANENT_GAME_NOTIFICATION", None)
        vars(self).setdefault("lastString", None)
        vars(self).setdefault("string", None)
        vars(self).setdefault("point", None)
        vars(self).setdefault("width", 0)

    def _init_fields(self):
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotification import GameNotification
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.gameTickTimeDelayHelper = GameTickTimeDelayHelperFactory.getInstance()
        self.EMPTY_STRING = StringUtil.getInstance().EMPTY_STRING
        self.displayInfo_pPlayerGameNotificationHud = DisplayInfoSingleton.getInstance()
        self.timeDelayHelper = TimeDelayHelper(0)
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
        self.gameNotification = GameNotification()
        self.permanentGameNotification = GameNotification()
        self.setAndRemoveProcessor = SetAndRemoveProcessor(self)
        self.nextUnremoveableProcessor = NextUnremoveableProcessor(self)
        self.processor = Processor.getInstance()
        self.PERMANENT_GAME_NOTIFICATION = "Permanent Game Notification: "
        self.lastString = StringUtil.getInstance().EMPTY_STRING
        self.string = self.EMPTY_STRING
        self.point = CustomGPoint.NULL_CUSTOM_POINT
        if "width" not in vars(self): self.width = 0
    

    @java_hints(location="int", direction="int", bufferZone="int", basicColor="BasicColor")
    def __init__(self, location, direction, bufferZone, basicColor):
        PlayerGameNotificationHud._java_defaults(self)
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(PlayerGameNotificationHud, self).__init__(location, direction, bufferZone, basicColor)
        PlayerGameNotificationHud._init_fields(self)
        self.circularIndexUtil = CircularIndexUtil.createInstance(0)
        gameNotificationEventHandler = GameNotificationEventHandler.getInstance()
        gameNotificationEventHandler.removeAllListeners()
        gameNotificationEventHandler.addListenerInterface(self)
    

    @java_hints(graphics="Graphics")
    def updateMeasurement(self, graphics):
        from ab.javax.microedition.lcdui.Font import Font
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.org.allbinary.canvas.Processor import Processor
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        try:
            java_super_call(super(PlayerGameNotificationHud, self), "updateMeasurement", graphics)
            font = graphics.getFont()
            self.width = font.stringWidth(self.string)
            self.processor.process()
            self.processor = Processor.getInstance()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            logUtil = LogUtil.getInstance()
            commonStrings = CommonStrings.getInstance()
            logUtil.put(commonStrings.EXCEPTION, self, commonStrings.UPDATE, e)
    

    @java_hints(x="int", y="int")
    def getPoint(self, x, y):
        from ab.org.allbinary.graphics.CustomGPoint import CustomGPoint
        from ab.org.allbinary.graphics.GPoint import GPoint
        self.point = CustomGPoint.getInstance3(0, 0)
        self.point.setX(x)
        self.point.setY(y)
        return self.point
    

    @java_hints(string="str", seconds="int", basicColor="BasicColor", permanent="bool")
    def add(self, string, seconds, basicColor, permanent):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if permanent:
            if self.lastString != string:
                self.lastString = string
                self.logUtil.putF(unicode(StringMaker().append(self.PERMANENT_GAME_NOTIFICATION).append(string)), self, self.commonStrings.ADD)
            self.permanentGameNotification.add(string, seconds, basicColor)
            self.circularIndexUtil.setSize(self.permanentGameNotification.getSize())
        else:
            self.gameNotification.add(string, seconds, basicColor)
    

    # throws Exception
    def processTick(self):
        from ab.org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
        from ab.org.allbinary.game.GameAdState import GameAdState
        if self.timeDelayHelper.isTime(self.gameTickTimeDelayHelper.startTime):
            gameAdState = GameAdStateFactory.getInstance().getCurrentInstance()
            if gameAdState.isShowingAtLocation(self.getLocation()):
                self.offsetY = -54
            else:
                self.offsetY = 0
            if self.gameNotification.getSize() > 0:
                self.setAndRemove()
            elif self.permanentGameNotification.getSize() > 0:
                self.setNextUnremoveable()
            else:
                self.string = self.EMPTY_STRING
    

    # throws Exception
    def setAndRemove(self):
        self.string = self.gameNotification.stringList.removeAt(0)
        self.processor = self.setAndRemoveProcessor
        self.myFontProcessor = self.updateMyFontProcessor
    

    # throws Exception
    def setAndRemoveProcess(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.setX((self.displayInfo_pPlayerGameNotificationHud.getLastWidth() - self.width) >> 1)
        self.point.setX(self.getX())
        self.point.setY(self.getY())
        time = self.gameNotification.timeList.removeAt(0)
        iTime = (_jw if [_jw for _jw in (int(time) * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        if iTime == 0:
            iTime = 500
        self.timeDelayHelper.delay = iTime
        self.setBasicColorP(self.gameNotification.colorList.removeAt(0))
    

    # throws Exception
    def setNextUnremoveable(self):
        index = self.circularIndexUtil.getIndex()
        self.string = self.permanentGameNotification.stringList.objectArray[index]
        self.processor = self.nextUnremoveableProcessor
        self.myFontProcessor = self.updateMyFontProcessor
    

    # throws Exception
    def setNextUnremoveableProcess(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        index = self.circularIndexUtil.getIndex()
        self.setX((self.displayInfo_pPlayerGameNotificationHud.getLastWidth() - self.width) >> 1)
        self.point.setX(self.getX())
        self.point.setY(self.getY())
        time = self.permanentGameNotification.timeList.objectArray[index]
        setattr(self.timeDelayHelper, "delay", (_jw if [_jw for _jw in (int(time) * 1000,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.setBasicColorP(self.permanentGameNotification.colorList.objectArray[index])
        self.circularIndexUtil.next()
    

    def clear(self):
        self.gameNotification.clear()
        self.permanentGameNotification.clear()
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.myFontProcessor.process(graphics)
        java_super_call(super(PlayerGameNotificationHud, self), "paintString", graphics, self.string)
# from javax.microedition.lcdui.Font import Font
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.business.advertisement.GameAdStateFactory import GameAdStateFactory
# from org.allbinary.canvas.Processor import Processor
# from org.allbinary.game.GameAdState import GameAdState
# from org.allbinary.game.ag.layer.hud.basic.notification.GameNotification import GameNotification
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.graphics.CustomGPoint import CustomGPoint
# from org.allbinary.graphics.GPoint import GPoint
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.time.GameTickTimeDelayHelper import GameTickTimeDelayHelper
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil
from ab.org.allbinary.game.ag.layer.hud.basic.SetAndRemoveProcessor import SetAndRemoveProcessor
from ab.org.allbinary.game.ag.layer.hud.basic.NextUnremoveableProcessor import NextUnremoveableProcessor


