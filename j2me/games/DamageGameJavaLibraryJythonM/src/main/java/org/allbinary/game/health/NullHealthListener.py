# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.health

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.health.HealthListenerInterface import HealthListenerInterface


class NullHealthListener(HealthListenerInterface):
    NULL_HEALTH_LISTENER = None
    

    def onHealthChange(self):
        pass


def _NullHealthListener_NULL_HEALTH_LISTENER():
    return NullHealthListener()

lazy_static(NullHealthListener, "NULL_HEALTH_LISTENER", _NullHealthListener_NULL_HEALTH_LISTENER)

