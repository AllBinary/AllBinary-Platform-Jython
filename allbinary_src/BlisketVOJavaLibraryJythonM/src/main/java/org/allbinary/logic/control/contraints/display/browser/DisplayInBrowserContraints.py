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
from ab.org.allbinary.logic.control.contraints.display.browser.DisplayInBrowserContraintsInterface import DisplayInBrowserContraintsInterface


class DisplayInBrowserContraints(DisplayInBrowserContraintsInterface):

    def _init_fields(self):
        if "frameable" not in vars(self): self.frameable = False
        if "mountable" not in vars(self): self.mountable = False
        if "quickFrameable" not in vars(self): self.quickFrameable = False
        if "mountedLink" not in vars(self): self.mountedLink = None
    

    @java_hints(node="Node")
    def __init__(self, node):
        from ab.org.w3c.dom.Node import Node
        DisplayInBrowserContraints._init_fields(self)
    

    def isMountable(self):
        return self.mountable
    

    @java_hints(mountable="bool")
    def setMountable(self, mountable):
        self.mountable = mountable
    

    def isFrameable(self):
        return self.frameable
    

    @java_hints(frameable="bool")
    def setFrameable(self, frameable):
        self.frameable = frameable
    

    def isQuickFrameable(self):
        return self.quickFrameable
    

    @java_hints(quickFrameable="bool")
    def setQuickFrameable(self, quickFrameable):
        self.quickFrameable = quickFrameable
    

    def getMountedLink(self):
        return self.mountedLink
    

    @java_hints(mountedLink="str")
    def setMountedLink(self, mountedLink):
        self.mountedLink = mountedLink
# from org.w3c.dom.Node import Node


