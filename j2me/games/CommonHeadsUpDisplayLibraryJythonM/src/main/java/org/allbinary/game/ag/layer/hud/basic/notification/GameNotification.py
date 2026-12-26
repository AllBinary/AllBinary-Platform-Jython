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
# package org.allbinary.game.ag.layer.hud.basic.notification

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameNotification(object):
    NULL_GAME_NOTIFICATION_EVENT = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.stringList = BasicArrayListD()
        self.timeList = BasicArrayListD()
        self.colorList = BasicArrayListD()

    def __init__(self):
        GameNotification._init_fields(self)
    

    @java_hints(string="str", seconds="int", basicColor="BasicColor")
    def add(self, string, seconds, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        if not (self.stringList.contains(string)):
            self.stringList.add(string)
            self.timeList.add(seconds)
            self.colorList.add(basicColor)
    

    def clear(self):
        self.stringList.clear()
        self.timeList.clear()
        self.colorList.clear()
    

    def getSize(self):
        return self.stringList.size()
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _GameNotification_NULL_GAME_NOTIFICATION_EVENT():
    from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    from ab.org.allbinary.logic.NullUtil import NullUtil
    from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
    from ab.org.allbinary.logic.string.StringUtil import StringUtil
    return GameNotificationEvent(NullUtil.getInstance().NULL_OBJECT, StringUtil.getInstance().EMPTY_STRING, int(0), BasicColorFactory.getInstance().RED, BooleanFactory.getInstance().FALSE)

lazy_static(GameNotification, "NULL_GAME_NOTIFICATION_EVENT", _GameNotification_NULL_GAME_NOTIFICATION_EVENT)

