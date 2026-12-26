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
# package org.allbinary.logic.visual.transform.info.objectConfig.generator

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.logic.visual.transform.info.objectConfig.generator.TransformInfoObjectConfigGenerator import TransformInfoObjectConfigGenerator


@java_inherited_overloads
class StoreFileGenerator(TransformInfoObjectConfigGenerator):
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("output", None)
        vars(self).setdefault("fileAbPath", None)
        vars(self).setdefault("file", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "output" not in vars(self): self.output = None
        if "fileAbPath" not in vars(self): self.fileAbPath = None
        if "file" not in vars(self): self.file = None
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        StoreFileGenerator._java_defaults(self)
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.globals.URLGLOBALS import URLGLOBALS
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
        from ab.org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.path.AbPath import AbPath
        from ab.org.allbinary.logic.io.path.AbPathData import AbPathData
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
        from ab.org.allbinary.logic.string.regex.replace.Replace import Replace
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreInterface import TransformInfoHttpStoreInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        from ab.org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        super(StoreFileGenerator, self).__init__()
        StoreFileGenerator._init_fields(self)
        httpTransformInfoInterface = transformInfoInterface
        weblisketSession = WeblisketSession(httpTransformInfoInterface.getPropertiesHashMap(), httpTransformInfoInterface.getPageContext())
        stringBuffer = StringMaker()
        stringBuffer.append(URLGLOBALS.getWebappPath())
        stringBuffer.append(weblisketSession.getStoreName())
        stringBuffer.append(AbPathData.getInstance().SEPARATOR)
        abPath = AbPath(unicode(stringBuffer), StringUtil.getInstance().EMPTY_STRING)
        fileName = httpTransformInfoInterface.getPropertiesHashMap().get(InputOutputTypeData.getInstance().FILE)
        stringValidationUtil = StringValidationUtil.getInstance()
        if stringValidationUtil.isEmpty(fileName):
            transformInfoHttpStoreInterface = transformInfoInterface
            fileName = java_substring(transformInfoInterface.getName(), (_jw if [_jw for _jw in (len(transformInfoHttpStoreInterface.getStoreName()) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
            outputMappingHashMap = StdUtil.getInstance().createHashMap()
            outputMappingHashMap.put(TransformInfosData.getInstance().PREVIEW, "Preview")
            outputMappingHashMap.put(TransformInfosData.getInstance().SMALL_PREVIEW, "SmallPreview")
            outputMappingHashMap.put(CommonSeps.getInstance().SPACE, StringUtil.getInstance().EMPTY_STRING)
            replace = Replace(outputMappingHashMap)
            fileName = replace.all(fileName)
        if stringValidationUtil.isEmpty(fileName):
            raise Exception("TransformInfoObjectConfigGenerator FileName Not Specified")
        tempOutput = httpTransformInfoInterface.getPropertiesHashMap().get(InputOutputTypeData.getInstance().NAME)
        if stringValidationUtil.isEmpty(tempOutput):
            tempOutput = InputOutputTypeData.getInstance().DEFAULT
        self.output = tempOutput
        if stringValidationUtil.isEmpty(self.output):
            raise Exception("TransformInfoObjectConfigGenerator Output=extension Not Specified")
        stringBuffer = StringMaker()
        stringBuffer.append(fileName)
        stringBuffer.append(AbPathData.getInstance().EXTENSION_SEP)
        stringBuffer.append(self.output)
        abPath = AbPath(unicode(abPath), unicode(stringBuffer))
        self.fileAbPath = abPath
        self.file = AbFile.createAbFileFromAbPath(self.fileAbPath)
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("File: " + (_js if [_js for _js in (unicode(self.fileAbPath),)][0] is not None else "null"), self, self.commonStrings.CONSTRUCTOR)
    

    # throws Exception
    @java_hints(input="str")
    def process(self, input):
        from ab.java.io.ByteArrayInputStream import ByteArrayInputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.file.FileUtil import FileUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
        from ab.org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Processing", self, self.commonStrings.PROCESS)
        if not (self.file.exists()):
            self.file.createNewFile()
        if self.file.exists():
            inputStream = ByteArrayInputStream(java_get_bytes(input))
            FileUtil.getInstance().write(inputStream, self.file)
        else:
            raise Exception("Could Not Create: " + (_js if [_js for _js in (unicode(self.fileAbPath),)][0] is not None else "null"))
        if LogConfigTypes.LOGGING.contains(LogConfigTypeFactory.getInstance().VIEW):
            self.logUtil.putF("Processed", self, self.commonStrings.PROCESS)
        return StringUtil.getInstance().EMPTY_STRING
# from java.io.ByteArrayInputStream import ByteArrayInputStream
# from java.io.InputStream import InputStream
# from java.util.HashMap import HashMap
# from org.allbinary.globals.URLGLOBALS import URLGLOBALS
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.logic.communication.http.request.session.WeblisketSession import WeblisketSession
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.InputOutputTypeData import InputOutputTypeData
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.FileUtil import FileUtil
# from org.allbinary.logic.io.path.AbPath import AbPath
# from org.allbinary.logic.io.path.AbPathData import AbPathData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.string.StringValidationUtil import StringValidationUtil
# from org.allbinary.logic.string.regex.replace.Replace import Replace
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpInterface import TransformInfoHttpInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoHttpStoreInterface import TransformInfoHttpStoreInterface
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.allbinary.logic.visual.transform.info.TransformInfosData import TransformInfosData
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.logic.communication.log.config.type.LogConfigTypeFactory import LogConfigTypeFactory
# from org.allbinary.logic.communication.log.config.type.LogConfigTypes import LogConfigTypes


