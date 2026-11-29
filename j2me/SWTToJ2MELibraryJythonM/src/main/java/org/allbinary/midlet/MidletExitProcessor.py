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
# package org.allbinary.midlet

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
import sys
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class MidletExitProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("midlet", None)

    def _init_fields(self):
        if "midlet" not in vars(self): self.midlet = None
    

    def __init__(self, midlet):
        MidletExitProcessor._java_defaults(self)
        from ab.javax.microedition.midlet.MIDlet import MIDlet
        super(MidletExitProcessor, self).__init__()
        MidletExitProcessor._init_fields(self)
        self.midlet = midlet
    

    # throws Exception
    def process(self):
        __import__("ab.java.lang.System", fromlist=["System"]).System.exit(0)
# from javax.microedition.midlet.MIDlet import MIDlet


