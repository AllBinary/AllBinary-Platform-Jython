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
from ab.org.allbinary.graphics.paint.Paintable import Paintable


@java_inherited_overloads
class FormPaintable(Paintable):
    def _java_defaults(self):
        vars(self).setdefault("form", None)

    def _init_fields(self):
        if "form" not in vars(self): self.form = None
    

    def __init__(self, form):
        FormPaintable._java_defaults(self)
        super(FormPaintable, self).__init__()
        FormPaintable._init_fields(self)
        self.form = form
    

    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.form.paint(graphics)
    

    def getForm(self):
        return self.form
# from javax.microedition.lcdui.Graphics import Graphics


