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
# package org.allbinary.logic.communication.log.config.type

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogConfigTypeFactory(object):
    instance = None

    def _init_fields(self):
        self.NO_DESCRIPTION = "No Description"
        self.INIT_SERVER = LogConfigType("Init Server", self.NO_DESCRIPTION)
        self.LOBBY_SERVER = LogConfigType("Lobby Server", self.NO_DESCRIPTION)
        self.GAME_SERVER = LogConfigType("Game Server", self.NO_DESCRIPTION)
        self.GAME_SIMULATOR = LogConfigType("Game Simulator", self.NO_DESCRIPTION)
        self.CUSTOM_TYPES = LogConfigType("Custom Types", self.NO_DESCRIPTION)
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        return LogConfigTypeFactory.instance
    

    def __init__(self):
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        LogConfigTypeFactory._init_fields(self)
        LogConfigTypes.LOGGING.add(self.INIT_SERVER)
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
from ab.org.allbinary.logic.communication.log.config.type.LogConfigType import LogConfigType


def _LogConfigTypeFactory_instance():
    from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
    return LogConfigTypeFactory()

lazy_static(LogConfigTypeFactory, "instance", _LogConfigTypeFactory_instance)

