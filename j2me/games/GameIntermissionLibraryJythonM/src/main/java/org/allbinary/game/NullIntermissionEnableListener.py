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
# package org.allbinary.game

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.IntermissionEnableListenerInterface import IntermissionEnableListenerInterface


class NullIntermissionEnableListener(IntermissionEnableListenerInterface):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NullIntermissionEnableListener.SINGLETON
    

    def __init__(self):
        pass
    

    def notifyIntermission(self, enable):
        pass


def _NullIntermissionEnableListener_SINGLETON():
    return NullIntermissionEnableListener()

lazy_static(NullIntermissionEnableListener, "SINGLETON", _NullIntermissionEnableListener_SINGLETON)

