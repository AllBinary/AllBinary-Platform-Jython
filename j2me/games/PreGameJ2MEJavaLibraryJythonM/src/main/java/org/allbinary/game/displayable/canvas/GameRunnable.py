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
# package org.allbinary.game.displayable.canvas

from __future__ import absolute_import, division, print_function, unicode_literals

import time
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
import threading


class GameRunnable(object):

    def _init_fields(self):
        self.WAIT = 240
        self.FAST = 60
        self.waitInMillis = self.WAIT
    

    def __init__(self):
        GameRunnable._init_fields(self)
    

    def run(self):
        from ab.org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton
        DisplayInfoSingleton.getInstance().process()
    

    # throws Exception
    def processLoopSleep(self):
        time.sleep((self.waitInMillis) / 1000)
# from org.allbinary.graphics.displayable.DisplayInfoSingleton import DisplayInfoSingleton


