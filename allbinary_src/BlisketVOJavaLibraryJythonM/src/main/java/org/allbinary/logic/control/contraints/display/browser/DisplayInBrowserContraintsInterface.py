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
# package org.allbinary.logic.control.contraints.display.browser

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class DisplayInBrowserContraintsInterface(object):
    

    def isMountable(self):
        raise NotImplementedError()
    

    def isFrameable(self):
        raise NotImplementedError()
    

    def isQuickFrameable(self):
        raise NotImplementedError()
    

    @java_hints(canBeMounted="bool")
    def setMountable(self, canBeMounted):
        raise NotImplementedError()
    

    @java_hints(canBeFramed="bool")
    def setFrameable(self, canBeFramed):
        raise NotImplementedError()
    

    @java_hints(canBeQuickFramed="bool")
    def setQuickFrameable(self, canBeQuickFramed):
        raise NotImplementedError()
    

    @java_hints(mountedLink="str")
    def setMountedLink(self, mountedLink):
        raise NotImplementedError()
    

    def getMountedLink(self):
        raise NotImplementedError()


