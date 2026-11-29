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
# package org.allbinary.game.configuration.event

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.configuration.event.BaseChangedGameFeatureListener import BaseChangedGameFeatureListener


@java_inherited_overloads
class ChangedGameFeatureListener(BaseChangedGameFeatureListener):
    gameFeatureListener = None

    def __init__(self):
        super(ChangedGameFeatureListener, self).__init__()
    

    @staticmethod
    def getInstance():
        return ChangedGameFeatureListener.gameFeatureListener
    

    def isChangedGameConfiguration(self, gameConfiguration):
        from ab.org.allbinary.game.configuration.GameConfiguration import GameConfiguration
        return self.list_.contains(gameConfiguration)
# from org.allbinary.game.configuration.GameConfiguration import GameConfiguration


def _ChangedGameFeatureListener_gameFeatureListener():
    return ChangedGameFeatureListener()

lazy_static(ChangedGameFeatureListener, "gameFeatureListener", _ChangedGameFeatureListener_gameFeatureListener)

