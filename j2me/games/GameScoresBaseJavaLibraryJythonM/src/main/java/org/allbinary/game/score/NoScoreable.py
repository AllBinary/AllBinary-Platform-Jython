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
# package org.allbinary.game.score

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.score.Scoreable import Scoreable


@java_inherited_overloads
class NoScoreable(Scoreable):
    SINGLETON = None
    

    @staticmethod
    def getInstance():
        return NoScoreable.SINGLETON
    

    def __init__(self):
        super(NoScoreable, self).__init__(0)
    

    def addPoints(self, points):
        pass
    

    def removePoints(self, points):
        pass


def _NoScoreable_SINGLETON():
    return NoScoreable()

lazy_static(NoScoreable, "SINGLETON", _NoScoreable_SINGLETON)

