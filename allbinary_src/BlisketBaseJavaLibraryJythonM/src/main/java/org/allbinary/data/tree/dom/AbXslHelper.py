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
# package org.allbinary.data.tree.dom

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class AbXslHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return AbXslHelper.instance
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(xslFile="AbFile", xmlFile="AbFile")
    def translate_j2_1(self, xslFile, xmlFile):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        return (getattr(self, "translate_j2_3", self.translate) if type(self).__name__ == "AbXslHelper" else self.translate)(xslFile.getAbsolutePath(), xmlFile.getAbsolutePath())
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(xslPath="AbPath", xmlPath="AbPath")
    def translate_j2_2(self, xslPath, xmlPath):
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        return (getattr(self, "translate_j2_3", self.translate) if type(self).__name__ == "AbXslHelper" else self.translate)(xslPath.getPath(), xmlPath.getPath())
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(xsltFilePath="str", xmlFilePath="str")
    def translate_j2_3(self, xsltFilePath, xmlFilePath):
        from ab.org.allbinary.data.tree.dom.XslHelper import XslHelper
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        try:
            outputStream = ByteArrayOutputStream()
            return unicode(XslHelper.getInstance().translate(StreamSource(xsltFilePath), StreamSource(xmlFilePath), StreamResult(outputStream)))
        except Exception as e:
            raise e

    def translate(self, *args):
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "AbFile" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbFile" for base in type(args[1]).__mro__)):
            return AbXslHelper.__dict__["translate_j2_1"].__get__(self, AbXslHelper)(*args)
        if len(args) == 2 and True and (args[0] is None or any(base.__name__ == "AbPath" for base in type(args[0]).__mro__)) and (args[1] is None or any(base.__name__ == "AbPath" for base in type(args[1]).__mro__)):
            return AbXslHelper.__dict__["translate_j2_2"].__get__(self, AbXslHelper)(*args)
        if len(args) == 2:
            return AbXslHelper.__dict__["translate_j2_3"].__get__(self, AbXslHelper)(*args)
        implementation = AbXslHelper.__dict__.get("translate_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, AbXslHelper)(*args)
        return super(AbXslHelper, self).translate(*args)
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from javax.xml.transform.stream.StreamResult import StreamResult
# from javax.xml.transform.stream.StreamSource import StreamSource
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.path.AbPath import AbPath


def _AbXslHelper_instance():
    return AbXslHelper()

lazy_static(AbXslHelper, "instance", _AbXslHelper_instance)

