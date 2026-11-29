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
# package org.allbinary.game.input.motion.action

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameKeyCompleteMotionGestureInputEventFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.eventList = BasicArrayListD()

    def __init__(self):
        GameKeyCompleteMotionGestureInputEventFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameKeyCompleteMotionGestureInputEventFactory.SINGLETON
    

    def add(self, gameKeyCompleteMotionGestureInputEvent):
        self.eventList.add(gameKeyCompleteMotionGestureInputEvent)
    

    def updateAll(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).appendint(self.eventList.size())), self, "updateAll")
        for index in range(self.eventList.size() - 1, 0 - 1, -1):
            gameKeyCompleteMotionGestureInputEvent = self.eventList.objectArray[index]
            gameKeyCompleteMotionGestureInputEvent.update()
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GameKeyCompleteMotionGestureInputEventFactory_SINGLETON():
    return GameKeyCompleteMotionGestureInputEventFactory()

lazy_static(GameKeyCompleteMotionGestureInputEventFactory, "SINGLETON", _GameKeyCompleteMotionGestureInputEventFactory_SINGLETON)

