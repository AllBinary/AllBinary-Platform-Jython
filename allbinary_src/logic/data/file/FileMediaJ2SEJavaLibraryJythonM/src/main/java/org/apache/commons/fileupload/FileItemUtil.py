# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.apache.commons.fileupload

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FileItemUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.DEFAULT_CHARSET = "ISO-8859-1"

    def __init__(self):
        FileItemUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FileItemUtil.instance
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getString_j1_1(self, byteArray):
        return bytes(byteArray, self.DEFAULT_CHARSET).decode()
    

    # throws Exception
    # Java overloaded method with the same parameter count: Python keeps the last definition
    def getString_j1_2(self, fileItem):
        return unicode(self.getBytes(fileItem), self.DEFAULT_CHARSET)

    def getString(self, *args):
        if len(args) == 1 and True and (args[0] is None or isinstance(args[0], list)):
            return FileItemUtil.__dict__["getString_j1_1"].__get__(self, FileItemUtil)(*args)
        if len(args) == 1:
            return FileItemUtil.__dict__["getString_j1_2"].__get__(self, FileItemUtil)(*args)
        implementation = FileItemUtil.__dict__.get("getString_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FileItemUtil)(*args)
        return super(FileItemUtil, self).getString(*args)
    

    # throws Exception
    def getBytes(self, fileItem):
        from ab.java.io.ByteArrayOutputStream import ByteArrayOutputStream
        from ab.java.io.InputStream import InputStream
        from ab.org.allbinary.logic.io.StreamUtil import StreamUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        streamUtil = StreamUtil.getInstance()
        inputStream = None
        outputStream = None
        try:
            inputStream = fileItem.openStream()
            outputStream = ByteArrayOutputStream()
            if java_predicate(fileItem, "isFormField"):
                self.logUtil.putF("FileItemStream FieldName: " + unicode(fileItem.getFieldName()), self, "write()")
            else:
                stringBuffer = StringMaker()
                stringBuffer.append("Uploaded File FieldName: ")
                stringBuffer.append(fileItem.getFieldName())
                stringBuffer.append(" name = ")
                stringBuffer.append(fileItem.getName())
                self.logUtil.putF(unicode(stringBuffer), self, "write()")
            outputStream = streamUtil.get(inputStream, outputStream, [0] * (16384))
            return outputStream.toByteArray()
        finally:
            streamUtil.close(outputStream)
            streamUtil.close(inputStream)
    

    # throws Exception
    def write(self, fileItem, file):
        from ab.org.allbinary.logic.io.file.AbFile import AbFile
        from ab.org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
        fileItem.write(AbFileNativeUtil.get(file))
# from java.io.ByteArrayOutputStream import ByteArrayOutputStream
# from java.io.InputStream import InputStream
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.io.StreamUtil import StreamUtil
# from org.allbinary.logic.io.file.AbFile import AbFile
# from org.allbinary.logic.io.file.AbFileNativeUtil import AbFileNativeUtil
# from org.allbinary.logic.string.StringMaker import StringMaker


def _FileItemUtil_instance():
    return FileItemUtil()

lazy_static(FileItemUtil, "instance", _FileItemUtil_instance)

