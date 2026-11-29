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
# package org.allbinary.graphics.form

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.canvas.Processor import Processor


@java_inherited_overloads
class TempHorizontalFormProcessor(Processor):
    def _java_defaults(self):
        vars(self).setdefault("scrollCurrentSelectionForm", None)

    def _init_fields(self):
        if "scrollCurrentSelectionForm" not in vars(self): self.scrollCurrentSelectionForm = None
    

    def __init__(self, scrollCurrentSelectionForm):
        TempHorizontalFormProcessor._java_defaults(self)
        super(TempHorizontalFormProcessor, self).__init__()
        TempHorizontalFormProcessor._init_fields(self)
        self.scrollCurrentSelectionForm = scrollCurrentSelectionForm
    

    # throws Exception
    def process(self):
        self.scrollCurrentSelectionForm.processTempHorizontalForm()
        self.scrollCurrentSelectionForm.processor = Processor.getInstance()


