# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.time

from __future__ import absolute_import, division, print_function, unicode_literals

import time


class GameTickTimeDelayHelper(object):

    def _init_fields(self):
        if "timeDelta" not in vars(self): self.timeDelta = 0
        if "startTime" not in vars(self): self.startTime = 0
        if "lastStartTime" not in vars(self): self.lastStartTime = 0
    

    def __init__(self, startTime):
        GameTickTimeDelayHelper._init_fields(self)
        self.startTime = startTime
        self.lastStartTime = 0
    

    def setStartTime(self):
        self.startTime = int(time.time() * 1000)
        return self.startTime
    

    def loop(self):
        if self.lastStartTime == -9223372036854775808:
            self.timeDelta = 0
        else:
            self.timeDelta = int(time.time() * 1000) - self.lastStartTime
    

    def getTimeFromStart(self):
        return self.startTime - self.lastStartTime


