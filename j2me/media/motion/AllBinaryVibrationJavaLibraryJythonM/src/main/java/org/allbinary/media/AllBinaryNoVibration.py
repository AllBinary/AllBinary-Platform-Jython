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
# package org.allbinary.media

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME


@java_inherited_overloads
class AllBinaryNoVibration(AllBinaryVibrationME):
    NO_VIBRATION = None

    def __init__(self):
        super(AllBinaryNoVibration, self).__init__()
    

    def vibrate(self, duration, type_, volume):
        pass


def _AllBinaryNoVibration_NO_VIBRATION():
    return AllBinaryNoVibration()

lazy_static(AllBinaryNoVibration, "NO_VIBRATION", _AllBinaryNoVibration_NO_VIBRATION)

