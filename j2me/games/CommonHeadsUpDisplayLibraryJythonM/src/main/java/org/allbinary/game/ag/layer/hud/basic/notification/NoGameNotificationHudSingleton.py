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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NoGameNotificationHudSingleton(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.gameNotificationHud = GameNotificationHud.NULL_GAME_NOTIFICATION
    

    @staticmethod
    def getInstance():
        return NoGameNotificationHudSingleton.instance
    

    def __init__(self):
        from ab.org.allbinary.game.ag.layer.hud.basic.notification.NoGameGameNotificationHud import NoGameGameNotificationHud
        from ab.org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        NoGameNotificationHudSingleton._init_fields(self)
        try:
            basicHudFactory = BasicHudFactory.getInstance()
            self.gameNotificationHud = NoGameGameNotificationHud()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    def getGameNotificationHud(self):
        return self.gameNotificationHud
# from org.allbinary.game.graphics.hud.BasicHudFactory import BasicHudFactory
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.string.CommonStrings import CommonStrings
from ab.org.allbinary.game.ag.layer.hud.basic.notification.GameNotificationHud import GameNotificationHud


def _NoGameNotificationHudSingleton_instance():
    return NoGameNotificationHudSingleton()

lazy_static(NoGameNotificationHudSingleton, "instance", _NoGameNotificationHudSingleton_instance)

