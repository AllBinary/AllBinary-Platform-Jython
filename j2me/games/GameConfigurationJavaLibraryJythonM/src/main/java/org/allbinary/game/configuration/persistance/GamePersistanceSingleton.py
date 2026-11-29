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
# package org.allbinary.game.configuration.persistance

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance


@java_inherited_overloads
class GamePersistanceSingleton(KeyValuePersistance):
    GAME_PERSISTANCE = None
    

    @staticmethod
    def getInstance():
        return GamePersistanceSingleton.GAME_PERSISTANCE
    

    def __init__(self):
        from ab.org.allbinary.game.configuration.persistance.GamePersistanceStrings import GamePersistanceStrings
        super(GamePersistanceSingleton, self).__init__(GamePersistanceStrings.getInstance().SAVED_GAME_RECORD_ID)


def _GamePersistanceSingleton_GAME_PERSISTANCE():
    return GamePersistanceSingleton()

lazy_static(GamePersistanceSingleton, "GAME_PERSISTANCE", _GamePersistanceSingleton_GAME_PERSISTANCE)

