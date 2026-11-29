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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.org.allbinary.game.IntermissionInterface import IntermissionInterface


class Intermission(IntermissionInterface):

    def _init_fields(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        if "enabled" not in vars(self): self.enabled = False
        self.timeElapsedHelper = TimeDelayHelper(0)
        self.intermissionEnableListener = NullIntermissionEnableListener.getInstance()
    

    def __init__(self):
        Intermission._init_fields(self)
    

    def setListener(self, enableListener):
        self.intermissionEnableListener = enableListener
    

    def getTimeDelayHelper(self):
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        return self.timeElapsedHelper
    

    def setEnabled(self, enabled):
        self.enabled = enabled
        if java_predicate(self, "isEnabled"):
            self.getTimeDelayHelper().setStartTimeTNT()
        self.intermissionEnableListener.notifyIntermission(enabled)
    

    def isEnabled(self):
        return self.enabled
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper
from ab.org.allbinary.game.NullIntermissionEnableListener import NullIntermissionEnableListener


