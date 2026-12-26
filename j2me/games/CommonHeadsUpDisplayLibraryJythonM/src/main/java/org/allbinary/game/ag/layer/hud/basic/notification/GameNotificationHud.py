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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.game.graphics.hud.BasicHud import BasicHud
from ab.org.allbinary.game.layer.hud.event.GameNotificationListenerInterface import GameNotificationListenerInterface


@java_inherited_overloads
class GameNotificationHud(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(BasicHud, GameNotificationListenerInterface))
    NULL_GAME_NOTIFICATION = None
    def _java_defaults(self):
        vars(self).setdefault("METHOD_NAME", None)
        vars(self).setdefault("lastGameNotificationEvent", None)

    def _init_fields(self):
        self.METHOD_NAME = "onGameNotificationEvent"
        self.lastGameNotificationEvent = GameNotification.NULL_GAME_NOTIFICATION_EVENT
    

    @java_hints(location="int", direction="int", bufferZone="int", basicColor="BasicColor")
    def __init__(self, location, direction, bufferZone, basicColor):
        GameNotificationHud._java_defaults(self)
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(GameNotificationHud, self).__init__(location, direction, bufferZone, basicColor)
        GameNotificationHud._init_fields(self)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.logic.util.event.EventStrings import EventStrings
        ForcedLogUtil.log(EventStrings.getInstance().PERFORMANCE_MESSAGE, self)
    

    # throws Exception
    @java_hints(gameNotificationEvent="GameNotificationEvent")
    def onGameNotificationEvent(self, gameNotificationEvent):
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        if self.lastGameNotificationEvent is not gameNotificationEvent:
            self.lastGameNotificationEvent = gameNotificationEvent
            self.logUtil.putF(gameNotificationEvent.getString(), self, self.METHOD_NAME)
        self.add(gameNotificationEvent.getString(), gameNotificationEvent.getSeconds(), gameNotificationEvent.getBasicColorP(), gameNotificationEvent.getPermanent())
    

    @java_hints(string="str", seconds="int", basicColor="BasicColor", permanent="bool")
    def add(self, string, seconds, basicColor, permanent):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        pass
    

    # throws Exception
    def processTick(self):
        pass
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        pass
    

    def clear(self):
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.logic.util.event.EventStrings import EventStrings
from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotification import GameNotification


def _GameNotificationHud_NULL_GAME_NOTIFICATION():
    from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
    from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
    return GameNotificationHud(BasicHudFactory.getInstance().TOPCENTER, BasicHudFactory.getInstance().HORIZONTAL, 0, BasicColorFactory.getInstance().RED)

lazy_static(GameNotificationHud, "NULL_GAME_NOTIFICATION", _GameNotificationHud_NULL_GAME_NOTIFICATION)

