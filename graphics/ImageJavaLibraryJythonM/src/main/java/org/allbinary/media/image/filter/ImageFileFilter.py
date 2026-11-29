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
# package org.allbinary.media.image.filter

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
# from javax.swing.filechooser.FileFilter import FileFilter


#TWB - replace with file visitor version
@java_inherited_overloads
class ImageFileFilter(FileFilter):

    def __init__(self):
        super(ImageFileFilter, self).__init__()
    

    def accept(self, f):
        from ab.java.io.File import File
        if java_predicate(f, "isDirectory"):
            return True
        s = f.getName()
        i = s.rfind('.')
        if i > 0 and i < len(s) - 1:
            ext = s[i + 1:].lower()
            if java_equals(ext, "jpg") or java_equals(ext, "jpeg"):
                return True
        return False
    

    def getDescription(self):
        return "Accepts .jpg and .jpeg files"
# from java.io.File import File


