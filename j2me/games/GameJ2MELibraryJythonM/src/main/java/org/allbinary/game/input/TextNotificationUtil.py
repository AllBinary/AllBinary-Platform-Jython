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
# package org.allbinary.game.input

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TextNotificationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        self.TWO = SmallIntegerSingletonFactory.getInstance().getAt(2)
        self.FALSE = BooleanFactory.getInstance().FALSE
        self.gameNotificationEventHandler = GameNotificationEventHandler.getInstance()

    def __init__(self):
        TextNotificationUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TextNotificationUtil.instance
    

    # throws Exception
    @java_hints(message="str")
    def fireError(self, message):
        from ab.org.allbinary.media.audio.ErrorSound import ErrorSound
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        PrimaryPlayerQueueFactory.getInstance().add(ErrorSound.getInstance())
        self.fire(message)
    

    # throws Exception
    @java_hints(message="str")
    def fireNew(self, message):
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        PrimaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
        self.fire(message)
    

    # throws Exception
    @java_hints(message="str")
    def fireSuccess(self, message):
        from ab.org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
        from ab.org.allbinary.media.audio.SelectSound import SelectSound
        PrimaryPlayerQueueFactory.getInstance().add(SelectSound.getInstance())
        self.fire(message)
    

    # throws Exception
    @java_hints(message="str")
    def fire(self, message):
        from ab.org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        gameNotificationEvent = GameNotificationEvent(self, message, self.TWO, BasicColorFactory.getInstance().RED, self.FALSE)
        self.gameNotificationEventHandler.fireEvent(gameNotificationEvent)
# from org.allbinary.game.layer.hud.event.GameNotificationEvent import GameNotificationEvent
# from org.allbinary.game.layer.hud.event.GameNotificationEventHandler import GameNotificationEventHandler
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.media.audio.ErrorSound import ErrorSound
# from org.allbinary.media.audio.PrimaryPlayerQueueFactory import PrimaryPlayerQueueFactory
# from org.allbinary.media.audio.SelectSound import SelectSound


def _TextNotificationUtil_instance():
    return TextNotificationUtil()

lazy_static(TextNotificationUtil, "instance", _TextNotificationUtil_instance)

